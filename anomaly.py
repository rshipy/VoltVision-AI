
import pandas as pd
from sklearn.ensemble import IsolationForest

def detect_anomalies(df):

    data = df.copy()

    # Compare each customer's usage
    # against their own normal usage
    customer_median = data.groupby(
        "customer_id"
    )["units_kwh"].transform("median")

    data["usage_ratio"] = (
        data["units_kwh"] / customer_median
    )

    # Machine learning features
    features = data[
        ["usage_ratio", "temperature_c"]
    ]

    # Train anomaly detection model
    model = IsolationForest(
        contamination=0.02,
        random_state=42
    )

    predictions = model.fit_predict(features)

    # -1 means unusual, 1 means normal
    data["AI_Anomaly"] = predictions == -1

    return data
