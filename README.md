# Data Pulse – Facial Emotion Recognition

ABSTRACT  01

## Project Overview
1. INTRODUCTION...

## Repository Structure
```
DataPulse-FacialEmotionRecognition/
├── docs/                 # Project documentation (split into markdown files)
├── src/                  # Source code: Streamlit app, model, utils, firebase integration
├── public/               # Static assets and screenshots
├── .vscode/              # Editor settings (optional)
├── requirements.txt      # Python dependencies
├── README.md
└── .gitignore
```

## Quick start (Python / Streamlit)
1. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```
2. Run the Streamlit app:
```bash
streamlit run src/app.py
```

## Notes
- The `docs/` directory contains the split project documentation derived from the original PDF.
- `src/` contains starter placeholders for training/evaluation and Streamlit UI.
- Add your trained model (`emotion_model.h5`) into `src/model/` before running inference.
