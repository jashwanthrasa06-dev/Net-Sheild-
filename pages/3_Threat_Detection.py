import streamlit as st
import pandas as pd
from src.utils import DATA_PROCESSED
from src.prediction import predict_dataframe

st.set_page_config(page_title="Threat Detection | Net Shield AI", layout="wide")
st.title("🛡️ Dataset Threat Detection")
st.caption("Predictions are made on dataset rows with the same feature columns used during training.")
uploaded = st.file_uploader("Upload a CSV with the model feature columns", type=["csv"])
if uploaded:
    try:
        data = pd.read_csv(uploaded, low_memory=False)
        result = predict_dataframe(data)
        st.dataframe(pd.concat([data.reset_index(drop=True), result], axis=1), use_container_width=True)
        st.bar_chart(result["prediction"].value_counts())
    except Exception as exc:
        st.error(str(exc))
elif DATA_PROCESSED.exists():
    st.info("Upload a CSV containing the trained model's feature columns to run predictions.")
else:
    st.warning("Train a model first: python -m src.model_training")
