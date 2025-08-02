# AI CSV Interpreter

A simple web app that allows engineers to upload experimental data in CSV format and receive AI-generated insights using a free Hugging Face language model.

## Features
- Upload and preview CSV files
- Interactive charts with Plotly
- AI-generated interpretation of experiment results

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Hugging Face Spaces
1. Create a new Space (type: Streamlit)
2. Upload these files
3. Add your Hugging Face Inference API token in `app.py`
