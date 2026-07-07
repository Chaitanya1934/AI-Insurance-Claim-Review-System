import pandas as pd

df = pd.read_csv("../dataset/sample_claims.csv")

print("Columns:")
print(df.columns.tolist())

print("\nFirst Row:")
print(df.iloc[0])