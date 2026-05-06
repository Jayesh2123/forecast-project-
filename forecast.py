import pandas as pd

print("STARTING PROGRAM...")

df = pd.read_csv("data.csv")

print(df.head())
print(df.columns)