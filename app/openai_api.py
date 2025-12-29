from openai import OpenAI
import base64
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

prompt = "Make the person slightly look to the left. Keep all facial features the same."

image_path = "/home/umidjon/Downloads/Telegram Desktop/passport_5k/AA0000125-passport-image.jpeg"

result = client.images.edit(
    model="gpt-image-1",
    image=open(image_path, "rb"),
    prompt=prompt,
)

image_base64 = result.data[0].b64_json
image_bytes = base64.b64decode(image_base64)

with open("edited.png", "wb") as f:
    f.write(image_bytes)
