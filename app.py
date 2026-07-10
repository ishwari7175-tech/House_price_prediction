import streamlit as st

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="House Price Prediction",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# Hide Streamlit Menu
# --------------------------------------------------

st.markdown("""
<style>

#MainMenu{
    visibility:hidden;
}

footer{
    visibility:hidden;
}

header{
    visibility:hidden;
}

.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
}

.title{
    font-size:48px;
    font-weight:bold;
    color:#1E3A8A;
    margin-bottom:10px;
}

.subtitle{
    font-size:20px;
    color:#4B5563;
    margin-bottom:35px;
}

.card{
    background:#F8FAFC;
    padding:22px;
    border-radius:15px;
    border-left:6px solid #2563EB;
    box-shadow:0px 5px 15px rgba(0,0,0,0.08);
    margin-bottom:20px;
}

.card h3{
    color:#1E3A8A;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Dashboard
# --------------------------------------------------

st.markdown('<div class="title">House Price Prediction Dashboard</div>', unsafe_allow_html=True)

st.markdown(
"""
<div class="subtitle">
Predict Bengaluru house prices using Machine Learning with an interactive dashboard.
</div>
""",
unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="card">
        <h3>Project Overview</h3>
        <p>
        This application predicts house prices based on important property
        features such as location, total area, number of bedrooms, bathrooms,
        and balconies using a trained Linear Regression model.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        <h3>Application Modules</h3>
        <ul>
            <li>Home</li>
            <li>Predict Price</li>
            <li>Model Performance</li>
            <li>Data Insights</li>
            <li>About Project</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

st.subheader("Project Features")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("Dataset Records", "13,320+")

with c2:
    st.metric("Algorithm", "Linear Regression")

with c3:
    st.metric("Prediction", "Instant")

with c4:
    st.metric("Dashboard", "Interactive")

st.markdown("---")

st.info(
"""
Use the navigation menu on the left to access all sections of the application,
including prediction, model evaluation, data visualization, and project information.
"""
)