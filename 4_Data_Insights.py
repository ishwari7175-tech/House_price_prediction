import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Data Insights",
    layout="wide"
)

# ----------------------------
# Load Dataset
# ----------------------------

df = pd.read_csv("dataset/Bengaluru_House_Data.csv")

# ----------------------------
# CSS
# ----------------------------

st.markdown("""
<style>

.block-container{
    padding-top:1rem;
    padding-bottom:1rem;
}

.title{
    text-align:center;
    color:#2563EB;
    font-size:48px;
    font-weight:bold;
    margin-bottom:5px;
}

.subtitle{
    text-align:center;
    color:gray;
    font-size:20px;
    margin-bottom:20px;
}

.metric-box{
    background:linear-gradient(135deg,#2563EB,#3B82F6);
    color:white;
    border-radius:15px;
    padding:18px;
    text-align:center;
    box-shadow:0px 5px 15px rgba(0,0,0,.15);
}

.metric-box h1{
    font-size:34px;
    margin:0;
}

.metric-box p{
    margin:5px;
    font-size:17px;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------
# Header
# ----------------------------

st.markdown("<div class='title'>Data Insights Dashboard</div>", unsafe_allow_html=True)

st.markdown(
"<div class='subtitle'>Explore Bengaluru House Price Dataset using Interactive Visualizations</div>",
unsafe_allow_html=True)

# ----------------------------
# KPI Cards
# ----------------------------

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown(f"""
    <div class="metric-box">
    <p>Total Records</p>
    <h1>{len(df)}</h1>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="metric-box">
    <p>Locations</p>
    <h1>{df['location'].nunique()}</h1>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="metric-box">
    <p>Average Price</p>
    <h1>₹ {df['price'].mean():.2f} Lakhs</h1>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# ----------------------------
# Missing Values
# ----------------------------

st.subheader("Missing Values")

missing = df.isnull().sum().reset_index()
missing.columns = ["Column", "Missing"]

fig = px.bar(
    missing,
    x="Column",
    y="Missing",
    color="Missing",
    template="plotly_white"
)

fig.update_layout(height=450)

st.plotly_chart(fig, width="stretch")

st.divider()

# ----------------------------
# Price Distribution
# ----------------------------

st.subheader("House Price Distribution")

fig = px.histogram(
    df,
    x="price",
    nbins=50,
    color_discrete_sequence=["royalblue"],
    template="plotly_white"
)

fig.update_layout(height=450)

st.plotly_chart(fig, width="stretch")

st.divider()

# ----------------------------
# Bathrooms
# ----------------------------

st.subheader("Bathrooms Distribution")

fig = px.histogram(
    df,
    x="bath",
    color_discrete_sequence=["orange"],
    template="plotly_white"
)

fig.update_layout(height=450)

st.plotly_chart(fig, width="stretch")

st.divider()

# ----------------------------
# Balcony
# ----------------------------

st.subheader("Balcony Distribution")

fig = px.histogram(
    df,
    x="balcony",
    color_discrete_sequence=["green"],
    template="plotly_white"
)

fig.update_layout(height=450)

st.plotly_chart(fig, width="stretch")

st.divider()

# ----------------------------
# Top Locations
# ----------------------------

st.subheader("Top 10 Locations")

top = df["location"].value_counts().head(10).reset_index()
top.columns = ["Location", "Count"]

fig = px.bar(
    top,
    x="Location",
    y="Count",
    color="Count",
    template="plotly_white"
)

fig.update_layout(height=500)

st.plotly_chart(fig, width="stretch")

st.divider()

# ----------------------------
# Dataset Preview
# ----------------------------

st.subheader("Dataset Preview")

st.dataframe(df.head(20), width="stretch")

st.divider()

# ----------------------------
# Key Insights
# ----------------------------

st.subheader("Key Insights")

st.info("""
• Dataset contains over 13,000 property records.

• House prices vary significantly across different locations.

• Total area has a strong influence on house price.

• Number of bathrooms and BHK also affect price.

• Location is one of the most important prediction features.

• The dataset is suitable for machine learning based price prediction.
""")