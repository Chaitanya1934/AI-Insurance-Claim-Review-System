import pandas as pd
import os
import time

from agents.claim_analyzer import analyze_claim
from agents.image_analyzer import analyze_image
from agents.decision_engine import make_decision
from agents.evidence_validator import validate_evidence
from agents.risk_assessor import assess_risk

from utils.severity_rank import severity_score


claims_df = pd.read_csv("../dataset/claims.csv")
user_history_df = pd.read_csv("../dataset/user_history.csv")

results = []

# Process first 20 rows
for idx, row in claims_df.head(20).iterrows():

    print(f"\nProcessing {idx + 1}/20")

    user_id = row["user_id"]
    claim_object = row["claim_object"]
    user_claim = row["user_claim"]
    image_paths_raw = row["image_paths"]

    # -----------------------------
    # Claim Analysis
    # -----------------------------
    claim_data = analyze_claim(
        user_claim,
        claim_object
    )

    # -----------------------------
    # Image Analysis
    # -----------------------------
    image_paths = str(image_paths_raw).split(";")

    best_image_result = None
    best_image_id = "none"
    best_score = -1

    for image_path in image_paths:

        image_path = image_path.strip()

        full_path = os.path.join(
            "..",
            "dataset",
            image_path
        )

        try:

            image_result = analyze_image(full_path)

            score = severity_score(
                image_result.get(
                    "severity",
                    "low"
                )
            )

            if score > best_score:

                best_score = score
                best_image_result = image_result

                best_image_id = (
                    os.path.basename(image_path)
                    .replace(".jpg", "")
                )

        except Exception as e:

            print(
                f"Image Error: {image_path}"
            )

            print(e)

    # -----------------------------
    # Fallback
    # -----------------------------
    if best_image_result is None:

        best_image_result = {
            "claim_object": claim_object,
            "issue_type": "unknown",
            "object_part": "unknown",
            "severity": "unknown",
            "valid_image": False
        }

        best_image_id = "none"

    # -----------------------------
    # Evidence Validation
    # -----------------------------
    evidence_result = validate_evidence(
        best_image_result
    )

    # -----------------------------
    # Risk Assessment
    # -----------------------------
    history_match = user_history_df[
        user_history_df["user_id"] == user_id
    ]

    if len(history_match) > 0:

        risk_flags = assess_risk(
            history_match.iloc[0]
        )

    else:

        risk_flags = "none"

    # -----------------------------
    # Final Decision
    # -----------------------------
    decision_result = make_decision(
        claim_data,
        best_image_result
    )

    # -----------------------------
    # Output Row
    # -----------------------------
    results.append({

        "user_id":
            user_id,

        "image_paths":
            image_paths_raw,

        "user_claim":
            user_claim,

        "claim_object":
            claim_object,

        "evidence_standard_met":
            evidence_result.get(
                "evidence_standard_met",
                False
            ),

        "evidence_standard_met_reason":
            evidence_result.get(
                "evidence_standard_met_reason",
                ""
            ),

        "risk_flags":
            risk_flags,

        "issue_type":
            best_image_result.get(
                "issue_type",
                "unknown"
            ),

        "object_part":
            best_image_result.get(
                "object_part",
                "unknown"
            ),

        "claim_status":
            decision_result.get(
                "claim_status",
                "not_enough_information"
            ),

        "claim_status_justification":
            decision_result.get(
                "claim_status_justification",
                ""
            ),

        "supporting_image_ids":
            best_image_id,

        "valid_image":
            best_image_result.get(
                "valid_image",
                False
            ),

        "severity":
            best_image_result.get(
                "severity",
                "unknown"
            )
    })

    # -----------------------------
    # Rate Limit Protection
    # -----------------------------
    time.sleep(12)

# ---------------------------------
# Save Output
# ---------------------------------

output_df = pd.DataFrame(results)

output_df.to_csv(
    "../dataset/output.csv",
    index=False
)

print("\nDONE")
print(
    f"Generated {len(output_df)} rows"
)