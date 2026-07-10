import streamlit as st
import pandas as pd
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import plotly.express as px

st.set_page_config(
    page_title="Model Performance",
    layout="wide"
)

# ---------------- CSS ---------------- #

st.markdown("""
<style>

.stApp{
    background:#F4F7FC;
}

.title{
    text-align:center;
    font-size:48px;
    font-weight:bold;
    color:#2563EB;
    margin-bottom:10px;
}

.subtitle{
    text-align:center;
    color:#6B7280;
    font-size:18px;
    margin-bottom:30px;
}

.metric-box{
    background:linear-gradient(135deg,#2563EB,#3B82F6);
    border-radius:18px;
    padding:22px;
    text-align:center;
    box-shadow:0px 8px 18px rgba(0,0,0,0.15);
    color:white;
}

.metric-box h4{
    color:white !important;
    margin-bottom:10px;
    font-size:18px;
}

.metric-box h2{
    color:white !important;
    font-size:34px;
    margin:0;
}

</style>
""", unsafe_allow_html=True)

st.markdown("<div class='title'>Model Performance Dashboard</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Evaluation of the Linear Regression Model</div>", unsafe_allow_html=True)

# ---------------- DATA ---------------- #

df = pd.read_csv("dataset/Bengaluru_House_Data.csv")

df["bhk"] = df["size"].str.extract(r"(\d+)").astype(float)
df = df[["total_sqft","bath","balcony","bhk","price"]]

df["total_sqft"] = pd.to_numeric(df["total_sqft"], errors="coerce")
df.dropna(inplace=True)

X = df[["total_sqft","bath","balcony","bhk"]]
y = df["price"]

X_train,X_test,y_train,y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

model = LinearRegression()
model.fit(X_train,y_train)

prediction = model.predict(X_test)

rmse = mean_squared_error(y_test,prediction)**0.5
r2 = r2_score(y_test,prediction)

# ---------------- TOP CARDS ---------------- #

c1,c2,c3,c4 = st.columns(4)

with c1:
    st.markdown(f"""
    <div class="metric-box">
        <h4>R² Score</h4>
        <h2>{r2:.2f}</h2>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="metric-box">
        <h4>RMSE</h4>
        <h2>{rmse:.2f}</h2>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="metric-box">
        <h4>Training Samples</h4>
        <h2>{len(X_train)}</h2>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown(f"""
    <div class="metric-box">
        <h4>Testing Samples</h4>
        <h2>{len(X_test)}</h2>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.write("")

# ---------------- SCATTER ---------------- #

fig = px.scatter(
    x=y_test,
    y=prediction,
    labels={
        "x":"Actual Price",
        "y":"Predicted Price"
    },
    title="Actual vs Predicted House Prices"
)

st.plotly_chart(fig, use_container_width=True)

# ---------------- FEATURE IMPORTANCE ---------------- #

importance = pd.DataFrame({
    "Feature":X.columns,
    "Coefficient":model.coef_
})

fig2 = px.bar(
    importance,
    x="Feature",
    y="Coefficient",
    color="Coefficient",
    title="Feature Importance"
)

st.plotly_chart(fig2, use_container_width=True)

# ---------------- SUMMARY ---------------- #

st.markdown("---")

st.subheader("Model Summary")

st.info(f"""
Algorithm : Linear Regression

Training Samples : {len(X_train)}

Testing Samples : {len(X_test)}

RMSE : {rmse:.2f}

R² Score : {r2:.2f}
""")