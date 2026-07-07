import pandas as pd

df = pd.read_csv("../dataset/sample_claims.csv")

print("=" * 50)
print("Sample Dataset Analysis")
print("=" * 50)

print("\nClaim Status Distribution:")
print(df["claim_status"].value_counts())

print("\nIssue Type Distribution:")
print(df["issue_type"].value_counts())

print("\nObject Part Distribution:")
print(df["object_part"].value_counts())

print("\nSeverity Distribution:")
print(df["severity"].value_counts())

print("\nClaim Objects:")
print(df["claim_object"].value_counts())