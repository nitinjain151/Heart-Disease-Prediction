import streamlit as st
import pandas as pd
from src.predict import predict_disease

st.set_page_config(
    page_title="Heart Disease Prediction",
    page_icon="❤️",
    layout="wide"
)

st.title("❤️ Heart Disease Prediction System")
st.markdown("### Predict the likelihood of heart disease using Machine Learning")

st.sidebar.header("About")
st.sidebar.info(
    """
    This application uses a Random Forest Classifier trained on
    the Heart Disease Dataset.

    Developed using:
    - Python
    - Scikit-learn
    - Streamlit
    """
)

st.header("Patient Information")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", 1, 120, 30)
    sex = st.selectbox("Sex", ["Male", "Female"])
    cp_options = {
    "Typical Angina": 0,
    "Atypical Angina": 1,
    "Non-anginal Pain": 2,
    "Asymptomatic": 3
}

cp = st.selectbox(
    "Chest Pain Type",
    list(cp_options.keys())
)

trestbps = st.number_input("Resting Blood Pressure", 80, 250, 120)
chol = st.number_input("Cholesterol", 100, 600, 200)
fbs = st.selectbox("Fasting Blood Sugar >120 mg/dl", ["No", "Yes"])

with col2:
    restecg_options = {
    "Normal": 0,
    "ST-T Wave Abnormality": 1,
    "Left Ventricular Hypertrophy": 2
}

restecg = st.selectbox(
    "Rest ECG",
    list(restecg_options.keys())
)
thalach = st.number_input("Maximum Heart Rate", 60, 250, 150)
exang = st.selectbox("Exercise Induced Angina", ["No", "Yes"])
oldpeak = st.number_input("Old Peak", 0.0, 10.0, 1.0)
slope_options = {
    "Upsloping": 0,
    "Flat": 1,
    "Downsloping": 2
}

slope = st.selectbox(
    "Slope",
    list(slope_options.keys())
)
ca = st.selectbox("Major Vessels", [0, 1, 2, 3, 4])
thal_options = {
    "Normal": 1,
    "Fixed Defect": 2,
    "Reversible Defect": 3
}

thal = st.selectbox(
    "Thal",
    list(thal_options.keys())
)

if st.button("🔍 Predict", use_container_width=True):

    patient = {
        "age": age,
        "sex": 1 if sex == "Male" else 0,
        "cp": cp_options[cp],
        "trestbps": trestbps,
        "chol": chol,
        "fbs": 1 if fbs == "Yes" else 0,
        "restecg": restecg_options[restecg],
        "thalach": thalach,
        "exang": 1 if exang == "Yes" else 0,
        "oldpeak": oldpeak,
        "slope": slope_options[slope],
        "ca": ca,
        "thal": thal_options[thal],
    }

    prediction, probability = predict_disease(patient)

    st.divider()

    st.subheader("Prediction Result")

    if prediction == 1:
        st.error("⚠️ High Risk of Heart Disease")

        st.info(
            "The model predicts a high likelihood of heart disease. "
            "Please consult a qualified healthcare professional for proper evaluation."
        )

    else:
        st.success("✅ Low Risk of Heart Disease")

        st.info(
        "The model predicts a low likelihood of heart disease based on the provided information."
        )

    st.subheader("Prediction Probability")

    st.progress(float(probability[1]))

    st.write(f"Heart Disease Probability : **{probability[1]*100:.2f}%**")
    st.write(f"No Heart Disease Probability : **{probability[0]*100:.2f}%**")



    st.divider()

st.caption(
    "⚠️ This application is for educational purposes only."
)