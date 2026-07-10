import streamlit as st

def show_hero():

    st.markdown("""
    <style>

    .hero{
        background: linear-gradient(135deg,#2563EB,#3B82F6,#6366F1);
        padding:50px;
        border-radius:20px;
        text-align:center;
        color:white;
        box-shadow:0 10px 25px rgba(0,0,0,.15);
        margin-bottom:30px;
    }

    .hero h1{
        font-size:48px;
        margin-bottom:15px;
    }

    .hero h3{
        font-size:26px;
        color:#E0F2FE;
        margin-bottom:20px;
    }

    .hero p{
        font-size:18px;
        line-height:1.8;
    }

    </style>
    """, unsafe_allow_html=True)

    st.markdown(
        """
<div class="hero">

<h1>🏠 House Price Prediction Dashboard</h1>

<h3>AI Powered Real Estate Price Estimation</h3>

<p>
Predict Bengaluru house prices instantly using a Machine Learning
Linear Regression model with an interactive dashboard.
</p>

<br>

<h4>
 Interactive Dashboard &nbsp; | &nbsp;
 Machine Learning &nbsp; | &nbsp;
⚡ Instant Prediction
</h4>

</div>
""",
        unsafe_allow_html=True,
    )

    st.write("")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("🏡 Houses", "13,320+")

    with col2:
        st.metric("🤖 Model", "Linear Regression")

    with col3:
        st.metric("📈 R² Score", "0.33")

    with col4:
        st.metric("⚡ Speed", "Instant")