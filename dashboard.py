import streamlit as st
import pickle

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

st.set_page_config(page_title="Iris ML Dashboard", page_icon="🌸")
st.title("🌸 Iris Flower Predictor")
st.write("Local MLOps Demo - Running offline")

st.sidebar.header("Flower Measurements")

sepal_length = st.sidebar.slider("Sepal Length", 4.0, 8.0, 5.1)
sepal_width = st.sidebar.slider("Sepal Width", 2.0, 4.5, 3.5)
petal_length = st.sidebar.slider("Petal Length", 1.0, 7.0, 1.4)
petal_width = st.sidebar.slider("Petal Width", 0.1, 2.5, 0.2)

if st.button("Predict"):
    names = {0: "setosa", 1: "versicolor", 2: "virginica"}
    pred_num = model.predict([[sepal_length, sepal_width, petal_length, petal_width]])[0]
    pred = names.get(pred_num, pred_num)
    st.success(f"Prediction: **{pred}**")
    st.balloons()