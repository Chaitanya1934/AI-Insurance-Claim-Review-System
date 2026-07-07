from agents.claim_analyzer import analyze_claim

claim = """
Customer: Hi, I found a dent on the rear bumper after parking.
Agent: Can you share a photo?
Customer: Yes.
"""

result = analyze_claim(
    claim,
    "car"
)

print(result)