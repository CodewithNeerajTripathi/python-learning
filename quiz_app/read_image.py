import os
import base64
import fitz
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

doc = fitz.open("jungle.pdf")
page = doc[0]
picture = page.get_pixmap(dpi=100)
png_bytes = picture.tobytes("png")
b64 = base64.b64encode(png_bytes).decode("utf-8")

response = client.chat.completions.create(
    model="qwen/qwen3.8-27b",
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "Write down all the text you can see in this image. Reply with only the text."},
                {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b64}"}},
            ],
        }
    ],
)

print(response.choices[0].message.content)