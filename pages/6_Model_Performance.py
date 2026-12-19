import streamlit as st
from pathlib import Path
from src.utils import MODEL_PATH

st.set_page_config(page_title="Model Performance | Net Shield AI", layout="wide")
st.title("📈 Model Performance")
if MODEL_PATH.exists():
    st.success("A trained model file is available.")
    st.write("Model file:", str(MODEL_PATH))
    st.info("Training accuracy and classification metrics are printed in the terminal when you run python -m src.model_training.")
else:
    st.warning("No trained model found. Run python -m src.model_training.")
