import subprocess

def generate_insights(stats_summary):
    """
    Generate insights from bank statement stats using local Ollama LLaMA 3.2.
    Make sure the model 'llama3.2' is installed in Ollama (`ollama pull llama3.2`).
    """
    prompt = f"""
    You are a personal finance analyst.

    Given the following bank statement statistics:

    {stats_summary}

    Your task:
    1. Identify spending patterns (e.g., recurring expenses, big spikes, frequent small transactions)
    2. Detect risks (e.g., over-reliance on one merchant, high subscription costs)
    3. Provide actionable recommendations to save money or optimize spending

    Rules:
    - Be concise and structured
    - Output in markdown with clear sections: Overview, Patterns, Risks, Recommendations
    - Quantify insights when possible
    - Avoid generic statements
    - Do NOT give financial advice, only analysis
    """

    try:
        # Pass prompt via stdin au lieu de --prompt
        result = subprocess.run(
            ["ollama", "run", "llama3.2"],
            input=prompt,
            capture_output=True,
            text=True,
            check=True
        )

        # Ollama renvoie JSON lines
        return result.stdout.strip()

    except subprocess.CalledProcessError as e:
        return f"Error generating insights: {e.stderr or e.stdout}"
