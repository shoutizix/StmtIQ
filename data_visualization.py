import streamlit as st
import pandas as pd
import plotly.express as px

# Suppose df est déjà chargé depuis CSV
# df["amount"], df["description"], df["date"] sont disponibles
def visualize_data(df):
    # 1️⃣ Dépenses vs Revenus
    total_spent = df[df["amount"] < 0]["amount"].sum()
    total_received = df[df["amount"] > 0]["amount"].sum()

    st.subheader("Spending vs Income")
    df_summary = pd.DataFrame({
        "Type": ["Spent", "Received"],
        "Amount": [-total_spent, total_received]  # Spent en positif pour visualisation
    })
    fig = px.bar(df_summary, x="Type", y="Amount", color="Type", text="Amount")
    st.plotly_chart(fig, use_container_width=True)

    # 2️⃣ Top 5 Merchants
    st.subheader("Top 5 Merchants")
    top_merchants = df.groupby("description")["amount"].sum().sort_values().head(5).reset_index()
    fig2 = px.bar(top_merchants, x="description", y="amount", text="amount", color="amount")
    st.plotly_chart(fig2, use_container_width=True)

    # 3️⃣ Histogramme des petites transactions
    SMALL_TRANSACTION_THRESHOLD = 10
    small_txns = df[df["amount"].abs() < SMALL_TRANSACTION_THRESHOLD]["amount"]
    st.subheader(f"Distribution of Small Transactions (<{SMALL_TRANSACTION_THRESHOLD})")
    fig3 = px.histogram(small_txns, nbins=10, labels={"value": "Amount"}, title="Small Transactions Histogram")
    st.plotly_chart(fig3, use_container_width=True)
