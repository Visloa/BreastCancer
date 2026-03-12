import streamlit as st
import pickle
import numpy as np

model = pickle.load(open("logistic_model.pkl", "rb"))

st.title("Prediction App")

features = []

for i in range(31):
    value = st.number_input(f"Feature {i+1}")
    features.append(value)

if st.button("Predict"):
    input_data = np.array([features])
    prediction = model.predict(input_data)
    if prediction[0]==1:
        st.write("Prediction: cancer")
    else:
        st.write("fine")