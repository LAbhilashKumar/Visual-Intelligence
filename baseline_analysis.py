import pandas as pd

df = pd.read_csv("behavior_dataset.csv")

features = [
    "Visible_Time",
    "Total_Distance",
    "Average_Speed",
    "Stopped_Time",
    "Direction_Changes",
    "Area_Covered"
]

print("=" * 60)
print("BASELINE STATISTICS")
print("=" * 60)

print("describing dataset\n",df[features].describe())

print("\n\nMedian")
print(df[features].median())

print("\n\n95th Percentile")
print(df[features].quantile(0.95))



# ****************************** Preprocessing *****************************
print("-"*40)
df = df[df["Visible_Time"] >= 8]
print(len(df))


df = pd.read_csv("behavior_dataset.csv")

df = df[df["Visible_Time"] >= 5]

df = df[df["Total_Distance"] > 0]

df = df.reset_index(drop=True)
df.to_csv("behavior_dataset_clean.csv", index=False)
print(df.shape)

