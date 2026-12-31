import numpy as np
import joblib
import pandas as pd

# ==========================================
# Model Paths
# ==========================================

MODEL_PATH = "models/isolation_forest.pkl"
SCALER_PATH = "models/scaler.pkl"
FEATURES_PATH = "models/features.pkl"


# gloabal variables
model = None
scaler = None
feature_names = None

# ==========================================
# Load Trained Model
# ==========================================

def load_model():

    global model
    global scaler
    global feature_names

    if model is None:
        model = joblib.load(MODEL_PATH)

    if scaler is None:
        scaler = joblib.load(SCALER_PATH)

    if feature_names is None:
        feature_names = joblib.load(FEATURES_PATH)




# ==========================================
# Feature Extraction
# ==========================================
def extract_features(person):

    # ----------------------------
    # Direct Features
    # ----------------------------

    visible_time = person.get("visible_time", 0)

    total_distance = person.get("total_distance", 0)

    avg_speed = person.get("avg_speed", 0)

    stopped_time = person.get("stopped_time", 0)

    direction_changes = person.get("direc_count", 0)

    area_covered = person.get("area_covered", 0)

    # ----------------------------
    # Speed Features
    # ----------------------------

    speed_history = person.get("speed_history", [])

    if len(speed_history) > 0:

        max_speed = max(speed_history)

        mean_speed = np.mean(speed_history)

        speed_variance = np.var(speed_history)

    else:

        max_speed = 0
        mean_speed = 0
        speed_variance = 0

    # ----------------------------
    # Trajectory Features
    # ----------------------------

    trajectory = person.get("trajectory", [])

    if len(trajectory) >= 2:

        start = np.array(trajectory[0])

        end = np.array(trajectory[-1])

        straight_distance = np.linalg.norm(end - start)

        if total_distance > 0:

            path_efficiency = min(
                straight_distance / total_distance,
                1.0
            )

        else:

            path_efficiency = 0

    else:

        path_efficiency = 0

    # ----------------------------
    # Placeholder
    # ----------------------------


    # ----------------------------
    # Feature Vector
    # ----------------------------

    ml_features = np.array([[
        visible_time,
        total_distance,
        avg_speed,
        stopped_time,
        direction_changes,
        area_covered
    ]])

    # ==========================================
    # Features for Explainability
    # ==========================================

    explain_features = {

        "Visible_Time": visible_time,
        "Total_Distance": total_distance,
        "Average_Speed": avg_speed,
        "Stopped_Time": stopped_time,
        "Direction_Changes": direction_changes,
        "Area_Covered": area_covered,

        "Max_Speed": max_speed,
        "Mean_Speed": mean_speed,
        "Speed_Variance": speed_variance,
        "Path_Efficiency": path_efficiency
    }

    return ml_features, explain_features
# ==========================================
# Prediction Function
# ==========================================

def predict_behavior(track_id, person):

    load_model()

    ml_features, explain_features = extract_features(person)

    feature_df = pd.DataFrame(
        ml_features,
        columns=feature_names
    )

    scaled = scaler.transform(feature_df)

    prediction = model.predict(scaled)[0]

    score = model.decision_function(scaled)[0]

    confidence = abs(score)


    return {

    "track_id": track_id,

    "prediction": int(prediction),

    "behavior": (
        "Anomalous Behaviour"
        if prediction == -1
        else "Normal Behaviour"
    ),

    "score": float(score),

    "confidence": float(confidence),

    "features": explain_features

}


