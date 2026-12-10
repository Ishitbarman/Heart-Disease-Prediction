import streamlit as st
import pandas as pd
import joblib

# Load the trained model
model = joblib.load('Logistic_Regression_heart.pkl')
scaler = joblib.load('scaler.pkl')
expected_columns = joblib.load('columns.pkl')

# The model was trained on the dataset's short codes, so map the
# readable labels shown in the UI back to those codes.
RESTING_ECG_CODES = {
    "Normal": "Normal",
    "ST-T wave abnormality": "ST",
    "Left ventricular hypertrophy": "LVH",
}
EXERCISE_ANGINA_CODES = {"No": "N", "Yes": "Y"}
ST_SLOPE_CODES = {"Upsloping": "Up", "Flat": "Flat", "Downsloping": "Down"}

st.title("Heart Disease Prediction App")
st.markdown("Provide the following details")

age = st.slider("Age",18,100,40)
sex = st.selectbox("Sex",["M","F"])
chest_pain = st.selectbox("Chest Pain type", ["ATA","NAP","TA","ASY"])
resting_bp = st.number_input("Resting Blood Pressure (mm Hg)", 80, 200, 120)
cholesterol = st.number_input("Cholesterol (mg/dL)", 100, 600, 200)
fasting_blood_sugar = st.selectbox("Fasting Blood Sugar > 120mg/dL", [0,1])
resting_ecg = st.selectbox("Resting ECG", ["Normal", "ST-T wave abnormality", "Left ventricular hypertrophy"])
max_hr = st.slider("Maximum Heart Rate", 70, 210, 150)
exercise_angina = st.selectbox("Exercise-Induced Angina", ["No", "Yes"])
oldpeak = st.slider("Oldpeak (ST Depression)", 0.0, 6.0, 1.0)
st_slope = st.selectbox("ST Slope", ["Upsloping", "Flat", "Downsloping"])

if st.button("Predict"):

    # Create a raw input dictionary
    raw_input = {
        'Age': age,
        'RestingBP': resting_bp,
        'Cholesterol': cholesterol,
        'FastingBS': fasting_blood_sugar,
        'MaxHR': max_hr,
        'Oldpeak': oldpeak,
        'Sex_' + sex: 1,
        'ChestPainType_' + chest_pain: 1,
        'RestingECG_' + RESTING_ECG_CODES[resting_ecg]: 1,
        'ExerciseAngina_' + EXERCISE_ANGINA_CODES[exercise_angina]: 1,
        'ST_Slope_' + ST_SLOPE_CODES[st_slope]: 1
    }

    # Create input dataframe
    input_df = pd.DataFrame([raw_input])

    # Fill in missing columns with 0s
    for col in expected_columns:
        if col not in input_df.columns:
            input_df[col] = 0

    # Reorder columns
    input_df = input_df[expected_columns]

    # Scale the input
    scaled_input = scaler.transform(input_df)

    # Make prediction
    prediction = model.predict(scaled_input)[0]

    # Show result
    if prediction == 1:
        st.error("⚠️ High Risk of Heart Disease")
    else:
        st.success("✅ Low Risk of Heart Disease")