import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

import base64
import uuid
from pathlib import Path

IMAGE_DIR = Path("images")
IMAGE_DIR.mkdir(exist_ok=True)

def save_base64_image(base64_str: str) -> str:
    image_bytes = base64.b64decode(base64_str)
    filename = f"{uuid.uuid4()}.png"
    filepath = IMAGE_DIR / filename

    with open(filepath, "wb") as f:
        f.write(image_bytes)

    return filename


# def generate_image(prompt: str):
#     result = client.images.generate(
#         model="gpt-image-1",
#         prompt=prompt,
#         size="1024x1024"
#     )
#     print(result)
#     return result.data[0].url

def generate_image(prompt: str):
    response = client.images.generate(
        model="gpt-image-1",
        prompt=prompt,
        size="1024x1024"
    )
    # img_base64 = response["images"][0]
    img_base64 = response.data[0].b64_json
    # image_bytes = base64.b64decode(img_base64)

    filename = save_base64_image(img_base64)

    return f"http://127.0.0.1:8000/images/{filename}"
