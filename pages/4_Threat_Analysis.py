import streamlit as st
import pandas as pd
from src.utils import DATA_PROCESSED

st.set_page_config(page_title="Threat Analysis | Net Shield AI", layout="wide")
st.title("🔎 Threat Analysis")
if not DATA_PROCESSED.exists():
    st.warning("Processed dataset not found. Train the model first.")
else:
    df = pd.read_csv(DATA_PROCESSED)
    counts = df["label"].value_counts().rename_axis("Threat / class").reset_index(name="Records")
    st.dataframe(counts, use_container_width=True)
    st.bar_chart(counts.set_index("Threat / class"))
    st.caption("Class names depend on the dataset and its label mapping.")
