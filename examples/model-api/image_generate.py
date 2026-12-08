"""Generate and refine an image with Muse Image ($0.01 per image).

    pip install openai
    $env:MODEL_API_KEY = "your-key"
    python image_generate.py
Source: https://dev.meta.ai/docs/image-generation
"""
import base64
import os

from openai import OpenAI

client = OpenAI(base_url="https://api.meta.ai/v1", api_key=os.environ["MODEL_API_KEY"])


def save(response, path):
    """Pick the image item by type, not position, then write it to disk."""
    b64 = next(o.result for o in response.output if o.type == "image_generation_call")
    with open(path, "wb") as f:
        f.write(base64.b64decode(b64))


# Turn 1: generate
t1 = client.responses.create(
    model="muse-image-1.0",
    input="Square social post, flat vector style: a coffee cup with steam shaped like a sunrise, white background",
)
save(t1, "post-v1.webp")

# Turn 2: refine from the previous response
t2 = client.responses.create(
    model="muse-image-1.0",
    previous_response_id=t1.id,
    input="Same layout. Change the palette to navy and gold.",
)
save(t2, "post-v2.webp")

# One-off, no conversation state (OpenAI Images compatible)
one = client.images.generate(
    model="muse-image-1.0",
    prompt="A watercolor red fox in a snowy forest, soft golden light",
    n=1,
    extra_body={"reasoning_strength": "low"},  # faster, single pass
)
with open("fox.webp", "wb") as f:
    f.write(base64.b64decode(one.data[0].b64_json))
print("saved post-v1.webp, post-v2.webp, fox.webp")
