from agents.evidence_validator import validate_evidence

sample = {
    "issue_type": "dent",
    "object_part": "rear_bumper",
    "valid_image": True
}

print(validate_evidence(sample))