import streamlit as st

def apply_ui():

    st.markdown("""
    <style>

    /* Background */
    .stApp {
        background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
    }

    /* Title */
    .main-title {
        text-align: center;
        font-size: 38px;
        font-weight: bold;
        color: white;
        margin-bottom: 10px;
    }

    /* Card */
    .card {
        background: rgba(255,255,255,0.05);
        backdrop-filter: blur(10px);
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.4);
        margin-bottom: 20px;
    }

    /* URL box */
    .url-box {
        background: #111827;
        padding: 10px;
        border-radius: 8px;
        color: #38bdf8;
        font-family: monospace;
    }

    /* Result */
    .safe {
        color: #22c55e;
        font-size: 22px;
        font-weight: bold;
        text-align: center;
    }

    .fraud {
        color: #ef4444;
        font-size: 22px;
        font-weight: bold;
        text-align: center;
    }

    /* Buttons */
    div.stButton > button {
        background: linear-gradient(90deg, #00c6ff, #0072ff);
        color: white;
        border-radius: 8px;
        height: 45px;
        font-size: 16px;
        border: none;
    }

    /* 🔥 FIX: Radio text */
    div[data-testid="stRadio"] label {
        color: white !important;
        font-weight: bold;
    }

    div[data-testid="stRadio"] div {
        color: white !important;
    }

    /* 🔥 FIX: Text input label (Enter Ad URL) */
    div[data-testid="stTextInput"] label {
        color: white !important;
        font-weight: bold;
    }

    </style>
    """, unsafe_allow_html=True)


def show_header():

    st.markdown(
        '<div class="main-title">AI Ad Fraud Detector</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div style="text-align:center; color:white; font-size:18px; margin-bottom:30px;">Real-Time Advertisement Security System</div>',
        unsafe_allow_html=True
    )


def show_ad(url):

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown(
    '<h3 style="color:white;">Advertisement Detected</h3>',
    unsafe_allow_html=True
)

    st.markdown(
        f'<div class="url-box">{url}</div>',
        unsafe_allow_html=True
    )

    st.markdown('</div>', unsafe_allow_html=True)


def show_result(prediction):

    if prediction == 0:
        st.markdown(
            '<div class="fraud">⚠ Fraud Advertisement Do Not Click</div>',
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            '<div class="safe">✅ Safe Advertisement</div>',
            unsafe_allow_html=True
        )