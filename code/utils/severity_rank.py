def severity_score(severity):

    scores = {
        "low": 1,
        "medium": 2,
        "high": 3
    }

    return scores.get(severity, 0)