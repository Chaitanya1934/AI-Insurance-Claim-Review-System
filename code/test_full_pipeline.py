import pandas as pd
import os

from agents.claim_analyzer import analyze_claim
from agents.image_analyzer import analyze_image
from agents.decision_engine import make_decision
from agents.evidence_validator import validate_evidence


df = pd.read_csv("../dataset/sample_claims.csv")

print("=" * 80)
print("TESTING FIRST 3 SAMPLE CASES")
print("=" * 80)

for idx in range(min(3, len(df))):

    row = df.iloc[idx]

    print("\n")
    print("=" * 80)
    print(f"CASE {idx + 1}")
    print("=" * 80)

    # Ground truth
    print("\nOFFICIAL ANSWER")
    print("-------------------")
    print("Issue Type:", row["issue_type"])
    print("Object Part:", row["object_part"])
    print("Claim Status:", row["claim_status"])
    print("Severity:", row["severity"])

    # Claim analysis
    claim_result = analyze_claim(
        row["user_claim"],
        row["claim_object"]
    )

    print("\nCLAIM ANALYZER")
    print("-------------------")
    print(claim_result)

    # First image only for now
    image_path = str(row["image_paths"]).split(";")[0]

    full_image_path = os.path.join(
        "..",
        "dataset",
        image_path
    )

    image_result = analyze_image(full_image_path)

    print("\nIMAGE ANALYZER")
    print("-------------------")
    print(image_result)

    evidence_result = validate_evidence(
        image_result
    )

    print("\nEVIDENCE VALIDATOR")
    print("-------------------")
    print(evidence_result)

    decision_result = make_decision(
        claim_result,
        image_result
    )

    print("\nDECISION ENGINE")
    print("-------------------")
    print(decision_result)

    print("\nCOMPARISON")
    print("-------------------")

    predicted_issue = image_result.get(
        "issue_type",
        "unknown"
    )

    predicted_part = image_result.get(
        "object_part",
        "unknown"
    )

    predicted_status = decision_result.get(
        "claim_status",
        "unknown"
    )

    print(
        f"Issue Match: {predicted_issue == row['issue_type']}"
    )

    print(
        f"Part Match: {predicted_part == row['object_part']}"
    )

    print(
        f"Status Match: {predicted_status == row['claim_status']}"
    )