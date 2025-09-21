import streamlit as st
import pickle 
from streamlit_option_menu import option_menu
import numpy as np

# Load models
loaded_model = pickle.load(open(r"C:\Users\2bo3isha\Desktop\ml\sav_models\diabetes_model.sav", 'rb'))
loaded_model2 = pickle.load(open(r"C:\Users\2bo3isha\Desktop\ml\sav_models\heart_disease_model.sav", 'rb'))
loaded_model3 = pickle.load(open(r"C:\Users\2bo3isha\Desktop\ml\sav_models\parkinsons_model.sav", 'rb'))

# Prediction functions
def prediction_diabetes(input_data):
    input_data = np.asarray(input_data, dtype=float).reshape(1, -1)
    prediction = loaded_model.predict(input_data)
    return "Diabetes" if prediction[0] == 1 else "No Diabetes"

def prediction_heart_disease(input_data):
    input_data = np.asarray(input_data, dtype=float).reshape(1, -1)
    prediction = loaded_model2.predict(input_data)
    return "Heart Disease" if prediction[0] == 1 else "No Heart Disease"

def prediction_parkinsons(input_data):
    input_data = np.asarray(input_data, dtype=float).reshape(1, -1)
    prediction = loaded_model3.predict(input_data)
    return "Parkinson's Disease" if prediction[0] == 1 else "No Parkinson's Disease"


# Main app
def main():
    st.title("🩺 Diseases Prediction System")

    # Sidebar selection
    st.sidebar.header("🩺 Diseases Prediction System")
    option = st.sidebar.selectbox(
        "Select a disease",
        ["Diabetes", "Heart Disease", "Parkinson's"],
    )
    
    if option == "Diabetes":
        col1, col2, col3 = st.columns(3)
        with col1:
            Pregnancies = st.number_input("Pregnancies", min_value=0, max_value=20, value=0)
        with col2:
            Glucose = st.number_input("Glucose", min_value=0, value=0)
        with col3:
            BloodPressure = st.number_input("Blood Pressure", min_value=0, value=0)
        with col1:
            SkinThickness = st.number_input("Skin Thickness", min_value=0, value=0)
        with col2:
            Insulin = st.number_input("Insulin", min_value=0, value=0)
        with col3:
            BMI = st.number_input("BMI", min_value=0.0, value=0.0)
        with col1:
            DiabetesPedigreeFunction = st.number_input("Diabetes Pedigree Function", min_value=0.0, value=0.0)
        with col2:
            Age = st.number_input("Age", min_value=0, value=0)

        if st.button("Predict Diabetes"):
            result = prediction_diabetes([Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age])
            st.success(result)
    elif option == "Heart Disease":
        col1, col2, col3 = st.columns(3)
        with col1:
            age = st.number_input("Age", min_value=0, value=50)
        with col2:
            sex = st.number_input("Sex (1=male,0=female)", min_value=0, max_value=1, value=1)
        with col3:
            cp = st.number_input("Chest Pain Type (0-3)", min_value=0, max_value=3, value=0)
        with col1:
            trestbps = st.number_input("Resting Blood Pressure", min_value=0, value=120)
        with col2:
            chol = st.number_input("Cholesterol", min_value=0, value=200)
        with col3:
            fbs = st.number_input("Fasting Blood Sugar >120 mg/dl (1=true,0=false)", min_value=0, max_value=1, value=0)
        with col1:
            restecg = st.number_input("Resting ECG (0-2)", min_value=0, max_value=2, value=0)
        with col2:
            thalach = st.number_input("Max Heart Rate", min_value=0, value=150)
        with col3:
            exang = st.number_input("Exercise Induced Angina (1=yes,0=no)", min_value=0, max_value=1, value=0)
        with col1:
            oldpeak = st.number_input("ST Depression", value=0.0)
        with col2:
            slope = st.number_input("Slope (0-2)", min_value=0, max_value=2, value=1)
        with col3:
            ca = st.number_input("Number of Major Vessels (0-3)", min_value=0, max_value=3, value=0)
        with col1:
            thal = st.number_input("Thal (0=normal,1=fixed defect,2=reversible defect)", min_value=0, max_value=2, value=1)

        if st.button("Predict Heart Disease"):
            result = prediction_heart_disease([age, sex, cp, trestbps, chol, fbs, restecg, thalach,
                                               exang, oldpeak, slope, ca, thal])
            st.success(result)

    else:  # Parkinson's
        col1, col2, col3 = st.columns(3)
        with col1:
            st.header("Parkinson's Disease Prediction")
        st.info("⚠️ Parkinson’s dataset has 22 features. Please provide all values.")
        input_features = []
        for col in range(22):
            with col1:
                input_features.append(st.number_input(f"Feature {col+1}", value=0.0))

        if st.button("Predict Parkinson's"):
            result = prediction_parkinsons(input_features)
            st.success(result)


if __name__ == "__main__":
    main()
