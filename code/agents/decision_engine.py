def make_decision(claim_data, image_data):

    # Invalid image
    if not image_data.get("valid_image", False):
        return {
            "claim_status": "not_enough_information",
            "claim_status_justification":
                "Submitted image is not suitable for automated review."
        }

    claimed_part = claim_data.get("claimed_part", "unknown")
    image_part = image_data.get("object_part", "unknown")

    claimed_issue = claim_data.get("claimed_issue", "unknown")
    image_issue = image_data.get("issue_type", "unknown")

    # Strong match
    if claimed_part == image_part:

        if claimed_issue == image_issue:
            return {
                "claim_status": "supported",
                "claim_status_justification":
                    f"Visible {image_issue} detected on {image_part}."
            }

        if image_issue != "none":
            return {
                "claim_status": "supported",
                "claim_status_justification":
                    f"Damage is visible on {image_part}."
            }

    # No visible damage
    if image_issue == "none":
        return {
            "claim_status": "contradicted",
            "claim_status_justification":
                f"No visible damage detected on {image_part}."
        }

    # Unknown image result
    if image_issue == "unknown":
        return {
            "claim_status": "not_enough_information",
            "claim_status_justification":
                "Unable to determine visible damage from image."
        }

    # Mismatch
    return {
        "claim_status": "contradicted",
        "claim_status_justification":
            f"Claim references {claimed_part} but visible damage appears on {image_part}."
    }