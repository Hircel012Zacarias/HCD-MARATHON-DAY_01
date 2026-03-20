import streamlit as st
import pickle
import numpy as np

model = pickle.load(open("model.pkl", "rb"))

st.title("🎓 Student Performance Predictor")

study = st.slider("Study Hours", 0.0, 12.0, 4.0)
sleep = st.slider("Sleep Hours", 0.0, 12.0, 7.0)
attendance = st.slider("Attendance (%)", 0.0, 100.0, 75.0)
screen = st.slider("Screen Time", 0.0, 12.0, 3.0)
extra = st.slider("Extracurricular", 0.0, 20.0, 2.0)

if st.button("Predict"):
    result = model.predict([[study, sleep, attendance, screen, extra]])
    st.write("Prediction:", round(result[0], 2))