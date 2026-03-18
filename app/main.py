import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import time
import pickle
from ml.feature_extraction import extract_features
from popup_simulator import show_popup
from ui_components import apply_ui, show_header, show_ad, show_result

# Load model
model = pickle.load(open("models/model.pkl","rb"))

# Apply UI
apply_ui()
show_header()

# Center container
container = st.container()

with container:

    mode = st.radio("Choose Mode", ["Manual Check", "Automatic Detection"])

    # ---------------- MANUAL ----------------
    if mode == "Manual Check":

        st.markdown('<div class="card">', unsafe_allow_html=True)

        url = st.text_input("Enter Ad URL")

        if st.button("Check Now"):

            if url:
                features = extract_features(url)
                prediction = model.predict([features])[0]

                show_ad(url)
                show_result(prediction)
            else:
                st.warning("Enter a URL")

        st.markdown('</div>', unsafe_allow_html=True)

    # ---------------- AUTO ----------------
    else:

        st.markdown('<div class="card">', unsafe_allow_html=True)

        placeholder = st.empty()

        if st.button("Start Monitoring"):

            for _ in range(15):

                ad = show_popup()

                features = extract_features(ad)
                prediction = model.predict([features])[0]

                with placeholder.container():
                    show_ad(ad)
                    show_result(prediction)

                time.sleep(3)

        st.markdown('</div>', unsafe_allow_html=True)