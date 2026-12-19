import pandas as pd

def prepare_features(df, label_column="label"):
    """Separate numeric model features from the target label."""
    if label_column not in df.columns:
        raise ValueError(f"Expected target column '{label_column}'.")
    X = df.drop(columns=[label_column]).select_dtypes(include="number").copy()
    y = df[label_column].astype(str).str.strip()
    return X, y
