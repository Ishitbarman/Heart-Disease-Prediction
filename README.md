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

Trained on a heart disease dataset of **918 patients** (missing cholesterol and blood pressure values of 0 are replaced with the column mean). Numeric features are standardised with a scaler fitted on the training split only. Five classifiers were compared on a held-out 20% test set, and Logistic Regression was chosen:

| Model | Accuracy | F1 Score |
|---|---|---|
| **Logistic Regression** | **86.41%** | **87.92%** |
| SVM (RBF kernel) | 85.87% | 87.62% |
| K-Nearest Neighbours | 85.33% | 87.08% |
| Naive Bayes | 84.78% | 86.14% |
| Decision Tree | 80.43% | 82.35% |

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
