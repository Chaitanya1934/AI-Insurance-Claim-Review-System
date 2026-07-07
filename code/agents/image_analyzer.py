from utils.normalizer import normalize_object_part
from PIL import Image
from utils.gemini_client import get_client
import json
import time

client = get_client()


def analyze_image(image_path):

    image = Image.open(image_path)

    prompt = """
You are an insurance damage assessment system.

Analyze the image from the perspective of an insurance claim review.

Focus on the primary claimable damage that is clearly visible.

Do NOT describe every visible damage.
Do NOT focus on secondary damage.

Identify the most relevant damaged part and issue type that an insurance reviewer would record.

Return ONLY valid JSON.

Allowed issue_type:
dent,
scratch,
crack,
glass_shatter,
broken_part,
missing_part,
torn_packaging,
crushed_packaging,
water_damage,
stain,
none,
unknown

Allowed severity:
low,
medium,
high

Allowed claim_object:
car,
laptop,
package,
unknown

Return:

{
  "claim_object":"",
  "issue_type":"",
  "object_part":"",
  "severity":"",
  "valid_image":true,
  "reason":""
}
"""

    response = None

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=[image, prompt]
            )
            break

        except Exception as e:

            print(
                f"Image Analyzer Retry {attempt + 1}/3: {e}"
            )

            if attempt == 2:
                return {
                    "claim_object": "unknown",
                    "issue_type": "unknown",
                    "object_part": "unknown",
                    "severity": "low",
                    "valid_image": False,
                    "reason":
                        "Gemini request failed after retries."
                }

            time.sleep(5)

    text = response.text.strip()

    if text.startswith("```json"):
        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

    try:

        result = json.loads(text)

        result["object_part"] = normalize_object_part(
            result.get("object_part", "unknown"),
            result.get("claim_object", "unknown")
        )

        return result

    except Exception:

        return {
            "claim_object": "unknown",
            "issue_type": "unknown",
            "object_part": "unknown",
            "severity": "low",
            "valid_image": False,
            "reason":
                f"Could not parse Gemini response: {text}"
        }