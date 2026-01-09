import streamlit as st
import pandas as pd
from data_visualization import visualize_data
from insight_generation_ollama import generate_insights

st.title("StmtIQ - Bank Statement Intelligence")
st.markdown(
    "Upload your bank statement and get a clear breakdown of your spending, "
    "patterns, risks, and actionable insights."
)

uploaded_file = st.file_uploader("Upload your bank statement (CSV or PDF (later))", type=["csv","pdf"])

if uploaded_file is None:
    st.info("Please upload a bank statement to proceed.")
else:
    st.success("File uploaded successfully!")
    st.write("Filename:", uploaded_file.name)
    st.write("File type:", uploaded_file.type)
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
        REQUIRED_COLUMNS = {"amount", "description", "date"}

        if not REQUIRED_COLUMNS.issubset(df.columns):
            st.error(
                f"CSV must contain columns: {REQUIRED_COLUMNS}. "
                f"Found: {set(df.columns)}"
            )
            st.stop()

        st.subheader("Preview of your data")
        st.dataframe(df.head())
        
        st.subheader("Spending Breakdown")
        df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
        df = df.dropna(subset=["amount"])
        total_spent = df[df["amount"] < 0]["amount"].sum()
        total_received = df[df["amount"] > 0]["amount"].sum()
        num_transactions = len(df)
        avg_transaction = df["amount"].mean()
        top_merchants = (
            df.groupby("description")["amount"]
            .sum()
            .sort_values()
            .head(5)
        )

        SMALL_TRANSACTION_THRESHOLD = 10
        num_small_transactions = len(df[df["amount"].abs() < SMALL_TRANSACTION_THRESHOLD])

        stats_summary = f"""
        Total spent: {abs(total_spent):.2f}
        Total received: {total_received:.2f}
        Number of transactions: {num_transactions}
        Average transaction: {avg_transaction:.2f}
        Small transactions (< {SMALL_TRANSACTION_THRESHOLD}): {num_small_transactions}

        Top merchants:
        {top_merchants.to_string()}
        """
        
        st.metric("Total spent", f"CHF {abs(total_spent):.2f}")
        st.metric("Total received", f"CHF {total_received:.2f}")
        st.metric("Transactions", num_transactions)
        st.metric("Avg transaction", f"CHF {avg_transaction:.2f}")

        st.subheader("Top merchants")
        st.dataframe(top_merchants.rename("Total amount (CHF)"))

        st.subheader("Ready for insights")
        st.info("Next step: Generate intelligent insights from your statement.")

        with st.spinner("Generating insights..."):
            llm_output = generate_insights(stats_summary)
        
        st.subheader("Insights Report")
        st.markdown(llm_output)

        st.download_button("Download report", llm_output, file_name="stmt_insights.md")

        visualize_data(df)