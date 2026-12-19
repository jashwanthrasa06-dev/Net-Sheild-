import joblib
import pandas as pd
from src.utils import MODEL_PATH, FEATURES_PATH

def load_model():
    if not MODEL_PATH.exists() or not FEATURES_PATH.exists():
        raise FileNotFoundError("Model not found. Run: python -m src.model_training")
    return joblib.load(MODEL_PATH), joblib.load(FEATURES_PATH)

def predict_dataframe(df):
    model, columns = load_model()
    missing = [c for c in columns if c not in df.columns]
    if missing:
        raise ValueError("Input is missing model features: " + ", ".join(missing[:10]))
    X = df[columns].apply(pd.to_numeric, errors="coerce").fillna(0)
    labels = model.predict(X)
    probabilities = model.predict_proba(X).max(axis=1) if hasattr(model, "predict_proba") else [None] * len(X)
    return pd.DataFrame({"prediction": labels, "confidence": probabilities})
