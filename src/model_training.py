import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
from src.data_preprocessing import preprocess_dataframe
from src.utils import DATA_RAW, DATA_PROCESSED, MODEL_DIR, MODEL_PATH, FEATURES_PATH, ensure_dirs

def main():
    ensure_dirs()
    if not DATA_RAW.exists():
        raise FileNotFoundError(f"Place your labelled CSV at: {DATA_RAW}")
    raw = pd.read_csv(DATA_RAW, low_memory=False)
    clean = preprocess_dataframe(raw)
    clean.to_csv(DATA_PROCESSED, index=False)

    X = clean.drop(columns=["label"])
    y = clean["label"]
    if y.nunique() < 2:
        raise ValueError("Training needs at least two distinct label classes.")
    stratify = y if y.value_counts().min() >= 2 else None
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=stratify
    )
    model = RandomForestClassifier(
        n_estimators=150, random_state=42, class_weight="balanced_subsample",
        n_jobs=-1
    )
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    print(f"Accuracy: {accuracy_score(y_test, predictions):.4f}")
    print(classification_report(y_test, predictions, zero_division=0))
    joblib.dump(model, MODEL_PATH)
    joblib.dump(list(X.columns), FEATURES_PATH)
    print(f"Model saved to {MODEL_PATH}")

if __name__ == "__main__":
    main()
