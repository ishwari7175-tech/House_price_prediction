import streamlit as st

def load_css():

    st.markdown("""
    <style>

    /* Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"]{
        font-family:'Poppins',sans-serif;
    }

    .stApp{
        background:#F4F7FC;
    }

    /* Sidebar */

    section[data-testid="stSidebar"]{
        background:#1E3A8A;
    }

    section[data-testid="stSidebar"] *{
        color:white;
    }

    /* Hero */

    .hero{

        background:linear-gradient(135deg,#2563EB,#38BDF8);

        padding:40px;

        border-radius:20px;

        color:white;

        box-shadow:0px 10px 25px rgba(0,0,0,.15);

    }

    .hero h1{

        font-size:48px;

        margin-bottom:10px;

    }

    .hero p{

        font-size:18px;

    }

    /* Cards */

    .card{

        background:white;

        border-radius:18px;

        padding:25px;

        text-align:center;

        box-shadow:0px 6px 18px rgba(0,0,0,.12);

        transition:.3s;

    }

    .card:hover{

        transform:translateY(-6px);

    }

    /* Info Box */

    .info{

        background:white;

        border-radius:20px;

        padding:25px;

        box-shadow:0px 6px 18px rgba(0,0,0,.12);

    }

    /* Button */

    .stButton>button{

        width:100%;

        background:#2563EB;

        color:white;

        border:none;

        border-radius:10px;

        padding:15px;

        font-size:18px;

        font-weight:bold;

    }

    .stButton>button:hover{

        background:#1D4ED8;

        color:white;

    }

    /* Footer */

    .footer{

        text-align:center;

        color:gray;

        padding:20px;

    }

    </style>
    """, unsafe_allow_html=True)