# ❤️ Heart Disease Prediction

A Streamlit web app that estimates whether a patient is at **high or low risk of heart disease** from 11 clinical measurements, using a **Logistic Regression** model.

> ⚠️ This is an educational project, not a medical tool. Do not use it for real diagnosis.

## Features

- Simple form with sliders and dropdowns for each clinical input
- Inputs are one-hot encoded and scaled exactly as during training
- Instant prediction: ⚠️ *High Risk* or ✅ *Low Risk*

## Input Features

| Feature | Description |
|---|---|
| Age | Age in years |
| Sex | M / F |
| Chest Pain Type | ATA, NAP, TA, ASY |
| Resting BP | Resting blood pressure (mm Hg) |
| Cholesterol | Serum cholesterol (mg/dL) |
| Fasting Blood Sugar | 1 if > 120 mg/dL, else 0 |
| Resting ECG | Normal, ST-T wave abnormality, LV hypertrophy |
| Max HR | Maximum heart rate achieved |
| Exercise Angina | Exercise-induced angina (Yes / No) |
| Oldpeak | ST depression induced by exercise |
| ST Slope | Up, Flat, Down |

## Model

Trained on a heart disease dataset of **918 patients**. Five classifiers were compared on a held-out test set, and Logistic Regression was chosen:

| Model | Accuracy | F1 Score |
|---|---|---|
| **Logistic Regression** | **86.96%** | **88.57%** |
| K-Nearest Neighbours | 86.41% | 88.15% |
| Naive Bayes | 85.33% | 86.83% |
| Decision Tree, SVM (RBF) | also evaluated | |

## Tech Stack

Python · Streamlit · scikit-learn · pandas · joblib

## Project Structure

```
├── app.py                          # Streamlit app
├── Logistic_Regression_heart.pkl   # Trained model
├── scaler.pkl                      # Fitted StandardScaler
├── columns.pkl                     # Feature columns expected by the model
└── requirements.txt
```

## Run It

```bash
git clone https://github.com/Ishitbarman/Heart-Disease-Prediction.git
cd Heart-Disease-Prediction
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Then open http://localhost:8501.
