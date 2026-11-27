
from pathlib import Path

import joblib
import pandas as pd
import numpy as np

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field


# -----------------------------
# PATHS
# -----------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_DIR = BASE_DIR / "saved_models"
DATA_DIR = BASE_DIR / "data"
RESULT_DIR = BASE_DIR / "results"

STATIC_DIR = BASE_DIR / "app" / "static"


# -----------------------------
# LOAD MODEL AND DATA
# -----------------------------

model = joblib.load(
    MODEL_DIR / "../saved_models/best_dropout_model.joblib"
)

feature_names = joblib.load(
    MODEL_DIR / "../saved_models/feature_names.joblib"
)

results = pd.read_csv(
    RESULT_DIR / "../results/model_comparison_results.csv"
)

importance = pd.read_csv(
    RESULT_DIR / "../results/feature_importance.csv"
)

target_data = pd.read_csv(
    DATA_DIR / "../data/cleaned_dataset.csv",
    usecols=["dropout"]
)


# -----------------------------
# FASTAPI
# -----------------------------

app = FastAPI(
    title="Student Dropout Prediction API",
    description="ML-powered student dropout prediction system",
    version="1.0.0"
)

app.mount(
    "/static",
    StaticFiles(directory=STATIC_DIR),
    name="static"
)


# -----------------------------
# REQUEST SCHEMA
# -----------------------------

class StudentData(BaseModel):
    features: dict[str, float]


# -----------------------------
# DASHBOARD ROUTE
# -----------------------------

@app.get("/")
def dashboard():
    return FileResponse(STATIC_DIR / "index.html")


# -----------------------------
# HEALTH CHECK
# -----------------------------

@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "model_loaded": model is not None
    }


# -----------------------------
# MODEL COMPARISON
# -----------------------------

@app.get("/api/metrics")
def get_metrics():

    return results.to_dict(orient="records")


# -----------------------------
# FEATURE IMPORTANCE
# -----------------------------

@app.get("/api/importance")
def get_importance():

    top_features = importance.sort_values(
        by="Importance",
        ascending=False
    ).head(15)

    return top_features.to_dict(orient="records")


# -----------------------------
# DATASET STATISTICS
# -----------------------------

@app.get("/api/statistics")
def get_statistics():

    counts = target_data["dropout"].value_counts()

    total = len(target_data)

    dropout_count = int(counts.get(1, 0))
    non_dropout_count = int(counts.get(0, 0))

    return {
        "total_students": total,
        "dropout_students": dropout_count,
        "non_dropout_students": non_dropout_count,
        "dropout_rate": round(
            dropout_count / total * 100, 2
        ),
        "retention_rate": round(
            non_dropout_count / total * 100, 2
        )
    }


# -----------------------------
# FEATURE INFORMATION
# -----------------------------

@app.get("/api/features")
def get_features():

    return {
        "features": feature_names
    }


# -----------------------------
# PREDICTION
# -----------------------------

@app.post("/api/predict")
def predict_dropout(data: StudentData):

    try:

        received = data.features

        missing = set(feature_names) - set(received)

        extra = set(received) - set(feature_names)

        if missing:
            raise HTTPException(
                status_code=422,
                detail={
                    "message": "Missing features",
                    "features": sorted(missing)
                }
            )

        if extra:
            raise HTTPException(
                status_code=422,
                detail={
                    "message": "Unexpected features",
                    "features": sorted(extra)
                }
            )

        input_df = pd.DataFrame(
            [[received[col] for col in feature_names]],
            columns=feature_names
        )

        if not np.isfinite(input_df.to_numpy()).all():
            raise HTTPException(
                status_code=422,
                detail="All feature values must be finite numbers."
            )

        probability = float(
            model.predict_proba(input_df)[0][1]
        )

        prediction = int(
            probability >= 0.5
        )

        return {
            "prediction": prediction,
            "result": (
                "At Risk of Dropout"
                if prediction == 1
                else "Not Predicted to Drop Out"
            ),
            "dropout_probability": round(
                probability * 100, 2
            ),
            "retention_probability": round(
                (1 - probability) * 100, 2
            )
        }

    except HTTPException:
        raise

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
