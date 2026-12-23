import streamlit as st
import requests

st.set_page_config(page_title="Iris ML Dashboard", page_icon="🌸")
st.title("🌸 Iris Flower Predictor")
st.write("Live MLOps Demo - Powered by your Render API")

st.sidebar.header("Flower Measurements")

sepal_length = st.sidebar.slider("Sepal Length", 4.0, 8.0, 5.1)
sepal_width = st.sidebar.slider("Sepal Width", 2.0, 4.5, 3.5)
petal_length = st.sidebar.slider("Petal Length", 1.0, 7.0, 1.4)
petal_width = st.sidebar.slider("Petal Width", 0.1, 2.5, 0.2)

if st.button("Predict"):
    with st.spinner("Calling live API..."):
        try:
            res = requests.post(
                "https://mlops-marks-api-1.onrender.com/predict",
                json={"features": [sepal_length, sepal_width, petal_length, petal_width]},
                timeout=30
            )
            pred = res.json().get("prediction", "unknown")
            st.success(f"Prediction: **{pred}**")
            st.balloons()
        except Exception as e:
            st.error(f"API error: {e} - API might be waking up, try again in 30 sec")