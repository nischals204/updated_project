import streamlit as st
import random

ads = [
    "http://free-win-prize.com",
    "https://amazon.com",
    "http://click-offer-now.net",
    "https://google.com",
    "http://bonus-offer-click.net",
    "https://github.com",
    "http://earn-money-fast.net"
]

def show_popup():

    ad = random.choice(ads)

    st.markdown(f"""
    <div style="
        position:fixed;
        bottom:20px;
        right:20px;
        width:300px;
        background:#1c1f26;
        color:white;
        padding:15px;
        border-radius:10px;
        box-shadow:0px 0px 15px rgba(0,0,0,0.6);
        z-index:1000;
    ">
        <b>🔥 Sponsored Ad</b><br><br>
        <span style="color:#00d4ff;">{ad}</span><br><br>
        <button style="
            padding:6px 12px;
            background:#00d4ff;
            border:none;
            color:black;
            border-radius:5px;
        ">Visit</button>
    </div>
    """, unsafe_allow_html=True)

    return ad