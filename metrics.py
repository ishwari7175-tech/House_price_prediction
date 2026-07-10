import streamlit as st

def show_metrics():

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown("""
        <div class="card">
        <h1>🏡</h1>
        <h2>13,320</h2>
        <p>House Records</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="card">
        <h1>🤖</h1>
        <h2>Linear Regression</h2>
        <p>Algorithm</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="card">
        <h1>📈</h1>
        <h2>0.33</h2>
        <p>R² Score</p>
        </div>
        """, unsafe_allow_html=True)

    with c4:
        st.markdown("""
        <div class="card">
        <h1>⚡</h1>
        <h2>Instant</h2>
        <p>Prediction</p>
        </div>
        """, unsafe_allow_html=True)