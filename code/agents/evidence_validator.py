def validate_evidence(image_data):

    if not image_data.get("valid_image", False):
        return {
            "evidence_standard_met": False,
            "evidence_standard_met_reason":
                "Image is not suitable for automated review."
        }

    if image_data.get("issue_type", "unknown") == "unknown":
        return {
            "evidence_standard_met": False,
            "evidence_standard_met_reason":
                "Unable to determine visible issue."
        }

    if image_data.get("object_part", "unknown") == "unknown":
        return {
            "evidence_standard_met": False,
            "evidence_standard_met_reason":
                "Unable to identify relevant object part."
        }

    return {
        "evidence_standard_met": True,
        "evidence_standard_met_reason":
            f"Visible {image_data['object_part']} with identifiable damage."
    }