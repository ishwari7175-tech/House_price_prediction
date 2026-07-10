import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Predict House Price",
    layout="wide"
)

# ---------------- Load Model ---------------- #

model = joblib.load("models/house_price_model.pkl")

# ---------------- CSS ---------------- #

st.markdown("""
<style>

.stApp{
    background:#F4F7FC;
}

.title{
    text-align:center;
    color:#2563EB;
    font-size:44px;
    font-weight:bold;
    margin-bottom:5px;
}

.subtitle{
    text-align:center;
    color:#6B7280;
    font-size:18px;
    margin-bottom:30px;
}

.result{
    background:linear-gradient(135deg,#2563EB,#3B82F6);
    color:white;
    padding:30px;
    border-radius:18px;
    text-align:center;
    font-size:30px;
    font-weight:bold;
    box-shadow:0px 8px 18px rgba(0,0,0,.15);
}

.stButton>button{
    width:100%;
    height:55px;
    border-radius:10px;
    background:#2563EB;
    color:white;
    border:none;
    font-size:18px;
    font-weight:bold;
}

.stButton>button:hover{
    background:#1D4ED8;
    color:white;
}

</style>
""", unsafe_allow_html=True)

# ---------------- Header ---------------- #

st.markdown("<div class='title'>Predict House Price</div>", unsafe_allow_html=True)

st.markdown(
"<div class='subtitle'>Enter the property details to estimate the house price.</div>",
unsafe_allow_html=True
)

# ---------------- Dashboard Cards ---------------- #

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("Dataset Records", "13,320+")

with c2:
    st.metric("Model", "Linear Regression")

with c3:
    st.metric("R² Score", "0.33")

with c4:
    st.metric("Prediction", "Instant")

st.markdown("---")

# ---------------- Inputs ---------------- #

left, right = st.columns(2)

with left:

    total_sqft = st.slider(
        "Total Area (sq.ft)",
        500,
        10000,
        1200
    )

    bath = st.slider(
        "Bathrooms",
        1,
        10,
        2
    )

with right:

    balcony = st.slider(
        "Balconies",
        0,
        5,
        1
    )

    bhk = st.slider(
        "Bedrooms (BHK)",
        1,
        10,
        2
    )

st.write("")

predict = st.button("Predict House Price")

# ---------------- Prediction ---------------- #

if predict:

    data = pd.DataFrame({
        "total_sqft":[total_sqft],
        "bath":[bath],
        "balcony":[balcony],
        "bhk":[bhk]
    })

    prediction = model.predict(data)[0]

    st.markdown(f"""
    <div class="result">

    Estimated House Price

    <br><br>

    ₹ {prediction:.2f} Lakhs

    </div>
    """, unsafe_allow_html=True)

    st.success("Prediction generated successfully.")

st.markdown("---")

# ---------------- Summary ---------------- #

st.subheader("Property Summary")

col1, col2 = st.columns(2)

with col1:
    st.info(f"Total Area : **{total_sqft} sq.ft**")
    st.info(f"Bedrooms (BHK) : **{bhk}**")

with col2:
    st.info(f"Bathrooms : **{bath}**")
    st.info(f"Balconies : **{balcony}**")

st.markdown("---")

st.caption("Developed using Python, Streamlit, Scikit-learn and Pandas")