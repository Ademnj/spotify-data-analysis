import pandas as pd

df = pd.read_csv("data/dataset.csv")

df = df.drop(columns=["Unnamed: 0"])
df = df.dropna()

print(f"Önce: {df.shape}")
df = df.drop_duplicates(subset=["track_id"])
print(f"Sonra: {df.shape}")

df["duration_sec"] = df["duration_ms"] /1000
df["duration_min"] = df["duration_ms"] / 60000

print(df.shape)
print(df.head())

#113.999 → 89.740 satır — 24.259 duplicate şarkı vardı -UPDATE YAPILDI-
