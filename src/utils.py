from pathlib import Path
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
DATA_RAW = ROOT / "data" / "raw" / "dataset.csv"
DATA_PROCESSED = ROOT / "data" / "processed" / "processed_data.csv"
MODEL_DIR = ROOT / "models"
MODEL_PATH = MODEL_DIR / "intrusion_model.pkl"
FEATURES_PATH = MODEL_DIR / "feature_columns.pkl"

def load_css():
    css_path = ROOT / "assets" / "styles.css"
    if css_path.exists():
        st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

def ensure_dirs():
    for folder in [ROOT / "data/raw", ROOT / "data/processed", MODEL_DIR, ROOT / "logs"]:
        folder.mkdir(parents=True, exist_ok=True)
