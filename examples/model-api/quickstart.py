"""Minimal Meta Model API call using the OpenAI SDK.

    pip install openai
    $env:MODEL_API_KEY = "your-key"     # PowerShell
    python quickstart.py
"""
import os

from openai import OpenAI

client = OpenAI(
    base_url="https://api.meta.ai/v1",
    api_key=os.environ["MODEL_API_KEY"],
)

response = client.responses.create(
    model="muse-spark-1.3",
    input="Classify as billing, bug, or feature request, with one sentence of reasoning: "
    "'I was charged twice for my October invoice.'",
)

print(response.output_text)
print("tokens:", response.usage.total_tokens)
