import streamlit as st

st.title("Heart Disease AI System")

st.write("Predicting heart disease risk...")

age = st.slider("Age", 20, 80, 50)

if st.button("Predict"):
    st.write("Low Risk")
    