from agents.decision_engine import make_decision

claim_data = {
    "claim_object": "car",
    "claimed_issue": "dent",
    "claimed_part": "rear_bumper"
}

image_data = {
    "claim_object": "car",
    "issue_type": "dent",
    "object_part": "rear_bumper",
    "severity": "medium",
    "valid_image": True
}

result = make_decision(
    claim_data,
    image_data
)

print(result)