import pandas as pd
from src.utils import DATA_RAW, DATA_PROCESSED, ensure_dirs

def find_label_column(columns):
    for col in columns:
        if str(col).strip().lower() in {"label", "class", "target", "attack"}:
            return col
    raise ValueError("No target column found. Rename the dataset target column to 'label'.")

def preprocess_dataframe(df):
    df = df.copy()
    df.columns = [str(c).strip() for c in df.columns]
    label_col = find_label_column(df.columns)
    df = df.replace([float("inf"), float("-inf")], pd.NA)
    df = df.dropna(subset=[label_col])
    # Keep numeric features for a reliable baseline; non-numeric columns are excluded.
    feature_df = df.drop(columns=[label_col]).select_dtypes(include="number")
    feature_df = feature_df.fillna(feature_df.median(numeric_only=True)).fillna(0)
    if feature_df.empty:
        raise ValueError("No numeric feature columns were found in the dataset.")
    result = feature_df.copy()
    result["label"] = df[label_col].astype(str).str.strip().values
    return result

def main():
    ensure_dirs()
    if not DATA_RAW.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_RAW}")
    raw = pd.read_csv(DATA_RAW, low_memory=False)
    clean = preprocess_dataframe(raw)
    DATA_PROCESSED.parent.mkdir(parents=True, exist_ok=True)
    clean.to_csv(DATA_PROCESSED, index=False)
    print(f"Saved {len(clean)} cleaned rows to {DATA_PROCESSED}")

if __name__ == "__main__":
    main()
