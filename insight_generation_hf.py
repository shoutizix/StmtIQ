from transformers import pipeline
import os
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

HF_TOKEN = os.getenv("HUGGINGFACE_TOKEN")
if not HF_TOKEN:
    raise ValueError("HUGGINGFACE_TOKEN not found. Make sure it's in your .env file.")

MODEL_ID = "meta-llama/Llama-3.2-3B-Instruct"

generator = pipeline("text-generation", model=MODEL_ID, device=0)

def generate_insights(stats_summary):
    # Prepare prompt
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


    response = generator(prompt, max_length=500, do_sample=False)
    print(response)
    return response[0]['generated_text']