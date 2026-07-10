import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="About Project",
    layout="wide"
)

# ---------------- CSS ---------------- #

st.markdown("""
<style>

.stApp{
    background:#F4F7FC;
}

.header{
    background:linear-gradient(135deg,#2563EB,#3B82F6);
    padding:40px;
    border-radius:18px;
    color:white;
    text-align:center;
    margin-bottom:30px;
    box-shadow:0px 8px 20px rgba(0,0,0,.15);
}

.metric{
    background:white;
    padding:20px;
    border-radius:15px;
    text-align:center;
    box-shadow:0px 6px 18px rgba(0,0,0,.08);
    border-left:5px solid #2563EB;
}

.metric h2{
    color:#2563EB;
}

.card{
    background:white;
    padding:25px;
    border-radius:15px;
    box-shadow:0px 6px 18px rgba(0,0,0,.08);
    margin-top:20px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- Header ---------------- #

st.markdown("""
<div class="header">

<h1 style="color:white;">House Price Prediction</h1>

<h3 style="color:white;">
Machine Learning Based Property Price Prediction
</h3>

<p style="font-size:18px;">
A web application developed using Python, Streamlit and Machine Learning
to predict residential property prices based on housing features.
</p>

</div>
""", unsafe_allow_html=True)

# ---------------- Cards ---------------- #

c1,c2,c3=st.columns(3)

with c1:
    st.markdown("""
    <div class="metric">
    <h2>13,320+</h2>
    <p>Property Records</p>
    </div>
    """,unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="metric">
    <h2>Linear Regression</h2>
    <p>Prediction Model</p>
    </div>
    """,unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="metric">
    <h2>Python & Streamlit</h2>
    <p>Technology Stack</p>
    </div>
    """,unsafe_allow_html=True)

# ---------------- Objective ---------------- #

st.markdown("""
<div class="card">

<h2>Project Objective</h2>

<p>

The objective of this project is to predict residential property prices
using Machine Learning techniques. The application analyses property
features such as area, bedrooms, bathrooms and balconies to estimate
the expected house price.

</p>

</div>
""",unsafe_allow_html=True)

# ---------------- Technologies ---------------- #

left,right=st.columns(2)

with left:

    st.markdown("""
    <div class="card">

    <h2>Technologies Used</h2>

    <ul>
    <li>Python</li>
    <li>Streamlit</li>
    <li>Pandas</li>
    <li>NumPy</li>
    <li>Scikit-learn</li>
    <li>Plotly</li>
    <li>Joblib</li>
    </ul>

    </div>
    """,unsafe_allow_html=True)

with right:

    st.markdown("""
    <div class="card">

    <h2>Project Features</h2>

    <ul>
    <li>Interactive Dashboard</li>
    <li>House Price Prediction</li>
    <li>Model Performance</li>
    <li>Data Insights</li>
    <li>Fast Prediction</li>
    <li>User Friendly Interface</li>

    </ul>

    </div>
    """,unsafe_allow_html=True)

st.markdown("---")

st.subheader("Technology Distribution")

tech=pd.DataFrame({

"Technology":[
"Python",
"Streamlit",
"Scikit-learn",
"Plotly",
"Pandas"
],

"Usage":[40,20,15,15,10]

})

fig=px.pie(

tech,

values="Usage",

names="Technology",

hole=.45,

color_discrete_sequence=px.colors.sequential.Blues_r

)

st.plotly_chart(fig,width="stretch")

st.markdown("---")

st.subheader("Project Workflow")

workflow=pd.DataFrame({

"Stage":[
"Collection",
"Cleaning",
"Training",
"Evaluation",
"Prediction"
],

"Progress":[100,100,100,100,100]

})

fig2=px.bar(

workflow,

x="Stage",

y="Progress",

text="Progress",

color="Progress",

color_continuous_scale="Blues"

)

st.plotly_chart(fig2,width="stretch")

st.markdown("---")

st.markdown("""
<div class="card">

<h2>Machine Learning Workflow</h2>

<ol>

<li>Data Collection</li>

<li>Data Cleaning</li>

<li>Feature Engineering</li>

<li>Model Training</li>

<li>Model Evaluation</li>

<li>House Price Prediction</li>

</ol>

</div>
""",unsafe_allow_html=True)

st.markdown("""

<center>

<b>Machine Learning Internship Project</b>

<br>

House Price Prediction Dashboard

<br>

2026

</center>

""",unsafe_allow_html=True)