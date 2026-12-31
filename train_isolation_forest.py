import pandas as pd
import joblib

from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import IsolationForest

# ==========================================================
# LOAD DATASET
# ==========================================================

df = pd.read_csv("behavior_dataset_clean.csv")

# ==========================================================
# FEATURES USED FOR TRAINING
# ==========================================================

features = [
    "Visible_Time",
    "Total_Distance",
    "Average_Speed",
    "Stopped_Time",
    "Direction_Changes",
    "Area_Covered"
]

X = df[features]

# ==========================================================
# FEATURE SCALING
# ==========================================================

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

# ==========================================================
# TRAIN ISOLATION FOREST
# ==========================================================

model = IsolationForest(

    n_estimators=200,

    contamination=0.05,

    random_state=42

)

model.fit(X_scaled)

# ==========================================================
# PREDICTIONS
# ==========================================================

predictions = model.predict(X_scaled)

scores = model.decision_function(X_scaled)

df["Prediction"] = predictions

df["Anomaly_Score"] = scores

# ==========================================================
# SORT DATASET
# Lowest score = Most Anomalous
# ==========================================================

df = df.sort_values(
    by="Anomaly_Score"
)

# ==========================================================
# SAVE MODELS
# ==========================================================

joblib.dump(
    model,
    "models/isolation_forest.pkl"
)

joblib.dump(
    scaler,
    "models/scaler.pkl"
)

joblib.dump(
    features,
    "models/features.pkl"
)

# ==========================================================
# SAVE SCORED DATASET
# ==========================================================

df.to_csv(
    "behavior_dataset_scored.csv",
    index=False
)

# ==========================================================
# TRAINING SUMMARY
# ==========================================================

normal = (predictions == 1).sum()

anomaly = (predictions == -1).sum()

print("\n========================================")
print("TRAINING SUMMARY")
print("========================================")

print(f"Total Samples          : {len(df)}")
print(f"Normal Behaviours      : {normal}")
print(f"Anomalous Behaviours   : {anomaly}")
print(f"Anomaly Percentage     : {(anomaly/len(df))*100:.2f}%")

# ==========================================================
# ANOMALY SCORE STATISTICS
# ==========================================================

print("\n========================================")
print("ANOMALY SCORE STATISTICS")
print("========================================")

print(df["Anomaly_Score"].describe())

# ==========================================================
# TOP 10 MOST ANOMALOUS SAMPLES
# ==========================================================

print("\n========================================")
print("TOP 10 MOST ANOMALOUS BEHAVIOURS")
print("========================================")

print(

    df[
        [
            "Anomaly_Score",
            "Prediction",
            "Visible_Time",
            "Stopped_Time",
            "Average_Speed",
            "Direction_Changes",
            "Area_Covered"
        ]
    ].head(10)

)

# ==========================================================
# SAVED FILES
# ==========================================================

print("\n========================================")
print("FILES SAVED")
print("========================================")

print("models/isolation_forest.pkl")
print("models/scaler.pkl")
print("models/features.pkl")
print("behavior_dataset_scored.csv")

print("\nIsolation Forest training completed successfully.")