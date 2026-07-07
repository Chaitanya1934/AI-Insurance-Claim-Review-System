def assess_risk(user_history_row):

    history_flags = str(
        user_history_row.get("history_flags", "")
    ).lower()

    history_summary = str(
        user_history_row.get("history_summary", "")
    ).lower()

    risk_flags = []

    suspicious_words = [
        "fraud",
        "exaggerated",
        "high risk",
        "repeat",
        "suspicious"
    ]

    for word in suspicious_words:

        if word in history_flags:
            risk_flags.append("user_history_risk")

        if word in history_summary:
            risk_flags.append("user_history_risk")

    if len(risk_flags) == 0:
        return "none"

    return ";".join(sorted(set(risk_flags)))