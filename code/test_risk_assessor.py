from agents.risk_assessor import assess_risk

sample_user = {
    "history_flags": "exaggerated_damage_pattern",
    "history_summary": "Several exaggerated claims"
}

print(
    assess_risk(sample_user)
)