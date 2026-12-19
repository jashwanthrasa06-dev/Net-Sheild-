# Net Shield AI

A student project starter for dataset-based network intrusion detection and threat monitoring.

## Setup (Windows PowerShell)
```powershell
py -3.11 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Place a labelled CSV dataset in `data/raw/dataset.csv`. The dataset must contain a target column named `label` or ` Label `. For CICIDS-style files, rename the target column to `label`. Run:

```powershell
python -m src.model_training
streamlit run app.py
```

The training script drops non-numeric columns and trains a Random Forest baseline. This is a teaching baseline, not a production IDS. Dataset feature columns must match those used by the model at prediction time.

Live packet capture is an optional demonstration. It requires Npcap and administrator privileges on Windows. Captured packet summaries are not automatically compatible with CICIDS/NSL-KDD model features; the live monitor therefore displays packet metadata and simple rule-based indicators separately.
