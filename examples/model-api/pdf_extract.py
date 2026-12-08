"""Extract structured data from a PDF with the Responses API.

UNVERIFIED: the docs say PDFs go in as `input_file` on Responses, and that structured
output and a Files API exist, but I did not read the exact parameter names. This follows the
OpenAI-compatible shape. Check https://dev.meta.ai/docs/overview (API reference) before use.

    pip install openai
    $env:MODEL_API_KEY = "your-key"
    python pdf_extract.py invoice.pdf
"""
import base64
import os
import sys

from openai import OpenAI

client = OpenAI(base_url="https://api.meta.ai/v1", api_key=os.environ["MODEL_API_KEY"])

path = sys.argv[1]
with open(path, "rb") as f:
    data = base64.b64encode(f.read()).decode()

response = client.responses.create(
    model="muse-spark-1.3",
    input=[
        {
            "role": "user",
            "content": [
                {
                    "type": "input_file",
                    "filename": os.path.basename(path),
                    "file_data": f"data:application/pdf;base64,{data}",
                },
                {
                    "type": "input_text",
                    "text": "Return JSON with keys vendor, invoice_number, date, total, currency. "
                    "Use null for anything not present. Do not guess.",
                },
            ],
        }
    ],
)
print(response.output_text)
