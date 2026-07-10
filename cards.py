import streamlit as st

def show_cards():

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="info">

        <h2>Project Overview</h2>

        <p>
        This project predicts Bengaluru house prices using a
        Machine Learning Linear Regression model trained on
        housing data.
        </p>

        <h3>Features</h3>

        <ul>
            <li>House Price Prediction</li>
            <li>Interactive Dashboard</li>
            <li>Model Performance</li>
            <li>Data Insights</li>
            <li>Saved ML Model</li>
            <li>Real-Time Prediction</li>
        </ul>

        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info">

        <h2>Technologies Used</h2>

        <ul>
            <li>Python</li>
            <li>Streamlit</li>
            <li>Pandas</li>
            <li>NumPy</li>
            <li>Scikit-Learn</li>
            <li>Plotly</li>
            <li>Joblib</li>
        </ul>

        <h3>Workflow</h3>

        <ol>
            <li>Load Dataset</li>
            <li>Data Cleaning</li>
            <li>Feature Engineering</li>
            <li>Train Linear Regression Model</li>
            <li>Evaluate Model</li>
            <li>Predict House Price</li>
        </ol>

        </div>
        """, unsafe_allow_html=True)