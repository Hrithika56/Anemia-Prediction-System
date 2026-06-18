import streamlit as st
import pickle
import numpy as np
import matplotlib.pyplot as plt


model = pickle.load(open("anemia_model.pkl", "rb"))


st.title(" Anemia Prediction System")

st.write("Enter patient blood test values to predict anemia.")


gender = st.selectbox("Gender", ["Female", "Male"])
gender = 0 if gender == "Female" else 1

hb = st.number_input("Hemoglobin", min_value=0.0, value=13.0)
mch = st.number_input("MCH", min_value=0.0, value=22.0)
mchc = st.number_input("MCHC", min_value=0.0, value=30.0)
mcv = st.number_input("MCV", min_value=0.0, value=85.0)

if st.button("Predict"):

    
    input_data = np.array([[gender, hb, mch, mchc, mcv]])

    prediction = model.predict(input_data)[0]

    probability = model.predict_proba(input_data)[0]

    st.subheader("Prediction Result")

    if prediction == 1:
        st.error(" Yes, Anemia Detected")
    else:
        st.success(" No Anemia")

   
    st.write(f"Probability of No Anemia: {probability[0]:.2f}")
    st.write(f"Probability of Anemia: {probability[1]:.2f}")

    
    labels = ["No Anemia", "Anemia"]
    values = [probability[0], probability[1]]

    fig, ax = plt.subplots()
    ax.bar(labels, values)

    ax.set_ylabel("Probability")
    ax.set_title("Prediction Probability")

    st.pyplot(fig)

    
    st.subheader("Entered Values")
    st.write({
        "Gender": "Male" if gender == 1 else "Female",
        "Hemoglobin": hb,
        "MCH": mch,
        "MCHC": mchc,
        "MCV": mcv
    })