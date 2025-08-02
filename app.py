# ✅ Always start with all imports
import os
import tempfile
from dotenv import load_dotenv

import streamlit as st
import pandas as pd
import plotly.express as px
import requests

# ✅ Load environment variables
load_dotenv()

# ✅ Get token AFTER import os
HF_TOKEN = os.getenv("HF_API_TOKEN")
headers = {"Authorization": f"Bearer {HF_TOKEN}"}

# ✅ Streamlit safe directory (for HF / limited envs)
temp_dir = tempfile.mkdtemp()
os.environ["STREAMLIT_HOME"] = temp_dir
os.environ["STREAMLIT_USER_SETTINGS"] = temp_dir
os.environ["STREAMLIT_TELEMETRY_DISABLED"] = "1"

# ✅ Streamlit App
st.title("📊 AI CSV Interpreter")
uploaded_file = st.file_uploader("Upload CSV", type="csv")

if uploaded_file:
    try:
        df = pd.read_csv(uploaded_file)
        st.subheader("Preview")
        st.dataframe(df.head())

        numeric_cols = df.select_dtypes(include="number").columns.tolist()
        if len(numeric_cols) < 2:
            st.warning("Need at least 2 numeric columns to plot.")
        else:
            x_axis = st.selectbox("X-axis", numeric_cols)
            y_axis = st.multiselect("Y-axis", numeric_cols, default=numeric_cols[1:2])
            if x_axis and y_axis:
                fig = px.line(df, x=x_axis, y=y_axis, title="Line Chart")
                st.plotly_chart(fig)

        st.subheader("📣 AI Analysis")
        prompt = f"Please analyze this dataset:\n{df.head(10).to_csv(index=False)}"

        with st.spinner("Calling AI..."):
            response = requests.post(
                "https://api-inference.huggingface.co/models/google/flan-t5-base",
                headers=headers,
                json={"inputs": prompt}
            )
            result = response.json()
            ai_output = result[0]['generated_text'] if isinstance(result, list) else str(result)
            st.success("AI Response:")
            st.write(ai_output)

    except Exception as e:
        st.error(f"Error: {e}")

