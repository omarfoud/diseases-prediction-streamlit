# 🩺 Diseases Prediction System (Streamlit App)

This project is an **interactive web application** built with **Streamlit** that allows users to predict:
- **Diabetes**
- **Heart Disease**
- **Parkinson's Disease**

by inputting their medical data. The app loads trained ML models (saved with `pickle`) and returns predictions in real-time.

---

## 📂 Project Structure

├── deploy_diseaes_models.py # Streamlit app (main code)
├── diabetes_model.sav # Pickled Diabetes model (Random Forest/SVM/Logistic Regression)
├── heart_disease_model.sav # Pickled Heart Disease model (Logistic Regression)
├── parkinsons_model.sav # Pickled Parkinson's model (SVM)
├── requirements.txt # Dependencies
└── README.md # Project documentation


> ⚠️ **Note:** Make sure to place the `.sav` model files in the correct path or adjust the script to point to their location.

---

## ⚙️ Requirements

Install dependencies using:

```bash
pip install -r requirements.txt

🚀 How to Run

Clone the repository:

git clone https://github.com/omarfoud/diseases-prediction-streamlit.git

cd diseases-prediction-streamlit

Make sure the .sav model files (diabetes_model.sav, heart_disease_model.sav, parkinsons_model.sav) are in the project directory.
If they are saved elsewhere, update the paths in the script accordingly.

Run the Streamlit app:

streamlit run deploy_diseaes_models.py

Open the app in your browser (Streamlit will provide a local URL).

🧠 Features

Sidebar Menu to select disease type.

Dynamic Input Fields based on selected disease.

Real-Time Predictions with results shown as success messages.

Support for Multiple Models in a single unified dashboard.

📸 Example Screens

Diabetes Prediction Form: Enter pregnancies, glucose, blood pressure, BMI, etc.

Heart Disease Form: Enter age, cholesterol, ECG results, heart rate, etc.

Parkinson’s Form: Enter 22 voice measurement features.

🔬 Tech Stack

Frontend: Streamlit

Backend: Python

Models: Pre-trained ML models (Random Forest / Logistic Regression / SVM)

Libraries: pickle, numpy, scikit-learn

📊 Example Output

✅ Prediction Result: Heart Disease

Or

✅ Prediction Result: No Diabetes

🤝 Contribution

Contributions are welcome! Open an issue or submit a pull request to improve the project.