from utils.normalizer import normalize_object_part
from utils.gemini_client import get_client
import json
import time

client = get_client()


def analyze_claim(user_claim, claim_object):

    prompt = f"""
You are an insurance claim extraction system.

Extract the user's actual insurance claim.

Claim object:
{claim_object}

Conversation:
{user_claim}

Return ONLY valid JSON.

claimed_issue must be EXACTLY ONE of:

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

Do NOT return full sentences in claimed_issue.
Do NOT explain.
Return only one label.

Return:

{{
    "claim_object":"",
    "claimed_issue":"",
    "claimed_part":"",
    "claim_summary":""
}}
"""

    response = None

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )
            break

        except Exception as e:

            print(
                f"Claim Analyzer Retry {attempt + 1}/3: {e}"
            )

            if attempt == 2:
                return {
                    "claim_object": claim_object,
                    "claimed_issue": "unknown",
                    "claimed_part": "unknown",
                    "claim_summary":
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

        result["claimed_part"] = normalize_object_part(
            result.get("claimed_part", "unknown"),
            result.get("claim_object", claim_object)
        )

        allowed_issues = {
            "dent",
            "scratch",
            "crack",
            "glass_shatter",
            "broken_part",
            "missing_part",
            "torn_packaging",
            "crushed_packaging",
            "water_damage",
            "stain",
            "none",
            "unknown"
        }

        if result.get("claimed_issue") not in allowed_issues:
            result["claimed_issue"] = "unknown"

        return result

    except Exception:

        return {
            "claim_object": claim_object,
            "claimed_issue": "unknown",
            "claimed_part": "unknown",
            "claim_summary":
                f"Unable to parse Gemini response: {text}"
        }