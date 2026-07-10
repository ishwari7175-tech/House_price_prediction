import streamlit as st

from components.style import load_css
from components.hero import show_hero
from components.metrics import show_metrics

st.set_page_config(
    page_title="Home",
    layout="wide"
)

load_css()

show_hero()

st.write("")
show_metrics()

st.write("")

st.markdown("""
<div class="info">

# 📌 Project Overview

This project predicts house prices using a Machine Learning Linear Regression model trained on the Bengaluru House Price dataset.

###  Features

-  House Price Prediction
-  Interactive Dashboard
-  Model Performance
-  Data Insights
-  Saved ML Model
-  Real-Time Prediction

</div>
""", unsafe_allow_html=True)

st.write("")

col1, col2 = st.columns(2)

with col1:

    st.markdown("""
<div class="info">

##  Technologies

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-Learn
- Joblib

</div>
""", unsafe_allow_html=True)

with col2:

    st.markdown("""
<div class="info">

##  Workflow

1. Load Dataset

2. Data Cleaning

3. Feature Selection

4. Model Training

5. Prediction

</div>
""", unsafe_allow_html=True)

st.write("")

st.info("👈 Use the sidebar to explore all pages of the dashboard.")

st.markdown("""
<div class="footer">

Made with using Python, Streamlit and Machine Learning

</div>
""", unsafe_allow_html=True)