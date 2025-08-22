import streamlit as st
import pandas as pd
import numpy as np
import pickle
import sqlite3

# Load trained model and scaler
model = pickle.load(open("diabetes_model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

# -------------------------------
# ✅ A. Function to save data to database
def save_to_db(data):
    conn = sqlite3.connect("diabetes_data.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO predictions (
            pregnancies, glucose, blood_pressure, skin_thickness, insulin,
            bmi, diabetes_pedigree, age, prediction, probability
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, data)
    conn.commit()
    conn.close()
# -------------------------------

st.title("🧪 Diabetes Prediction App")

# Input fields
preg = st.number_input("Pregnancies", 0, 20, 1)
glucose = st.number_input("Glucose", 0, 300, 120)
bp = st.number_input("Blood Pressure", 0, 150, 70)
skin = st.number_input("Skin Thickness", 0, 100, 20)
insulin = st.number_input("Insulin", 0, 900, 79)
bmi = st.number_input("BMI", 0.0, 70.0, 25.0)
dpf = st.number_input("Diabetes Pedigree Function", 0.0, 3.0, 0.5)
age = st.number_input("Age", 0, 120, 33)

input_data = np.array([[preg, glucose, bp, skin, insulin, bmi, dpf, age]])
scaled_input = scaler.transform(input_data)

# -------------------------------
# ✅ B. Prediction + Save to DB
if st.button("Predict"):
    prediction = model.predict(scaled_input)[0]
    prob = model.predict_proba(scaled_input)[0][1]

    # Save to database
    db_data = (preg, glucose, bp, skin, insulin, bmi, dpf, age, int(prediction), float(prob))
    save_to_db(db_data)

    # Display result
    if prediction == 1:
        st.error(f"⚠️ High risk of diabetes ({prob:.2%} probability)")
    else:
        st.success(f"✅ Low risk of diabetes ({prob:.2%} probability)")
# -------------------------------

# Optional: show previous predictions
if st.checkbox("📄 Show Stored Predictions"):
    conn = sqlite3.connect("diabetes_data.db")
    df = pd.read_sql_query("SELECT * FROM predictions ORDER BY timestamp DESC", conn)
    conn.close()
    st.dataframe(df)
