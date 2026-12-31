import pandas as pd

df = pd.read_csv(
    "cafeteria_dataset.csv",
    header=None
)

df.columns = [
    "Track_ID",
    "Entry_Time",
    "Visible_Time",
    "Total_Distance",
    "Average_Speed",
    "Stopped_Time",
    "Direction_Changes",
    "Direction_History",
    "Last_Direction",
    "Area_Covered"
]

df.to_csv(
    "behavior_dataset.csv",
    index=False
)

print(df.head())
print("\nDataset saved as behavior_dataset.csv")