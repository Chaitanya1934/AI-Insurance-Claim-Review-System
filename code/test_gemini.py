from dotenv import load_dotenv
from google import genai
from PIL import Image
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

image = Image.open(
    r"C:\Users\Chaitanya Rastogi\OneDrive\Desktop\Orchestrate\hackerrank-orchestrate-june26\dataset\images\sample\case_001\img_1.jpg"
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=[
        image,
        """
You are a damage assessment system.

Return ONLY valid JSON.

{
  "issue_type": "",
  "object_part": "",
  "severity": "",
  "claim_status": ""
}

Allowed issue_type values:
dent
scratch
crack
glass_shatter
broken_part
missing_part
torn_packaging
crushed_packaging
water_damage
stain
none
unknown

Allowed claim_status values:
supported
contradicted
not_enough_information

Analyze the image and fill the fields.
"""
    ]
)

print(response.text)