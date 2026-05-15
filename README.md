# Diabetes Prediction using Logistic Regression

## Project Overview
This project predicts whether a person is likely to have diabetes based on medical attributes using the **Logistic Regression** machine learning algorithm.

The model analyzes important health parameters and predicts whether the patient is diabetic (**Positive**) or non-diabetic (**Negative**).

This project demonstrates a complete machine learning workflow including:
- Data preprocessing
- Exploratory Data Analysis (EDA)
- Feature selection
- Model training
- Model evaluation
- Model deployment using Streamlit

---

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Streamlit
- Joblib / Pickle

---

## Project Structure

```bash
Diabetes-Prediction/
│
├── diabetes.csv
├── Logistic.ipynb
├── model.pkl
├── app.py
├── requirements.txt
└── README.md
```

---

## Dataset Information
This project uses medical diagnostic data to predict diabetes.

### Features Used
- Pregnancies
- Glucose
- Blood Pressure
- Skin Thickness
- Insulin
- BMI
- Diabetes Pedigree Function
- Age

### Selected Features for Deployment
To keep the application simple and user-friendly, only the most important features were used:

- Glucose
- BMI
- Age
- Diabetes Pedigree Function

### Target Variable
**Outcome**
- `0` → Non-Diabetic
- `1` → Diabetic

---

## Data Preprocessing
The following preprocessing steps were performed:

- Removed duplicate values
- Handled missing/invalid values
- Feature selection
- Train-test split
- Logistic Regression model training

---

## Model Used
### Logistic Regression
Logistic Regression is a supervised machine learning classification algorithm used for binary classification problems.

In this project, it predicts:

- **0 → No Diabetes**
- **1 → Diabetes**

---

## Model Performance
Model Accuracy:

```python
75%
```

Performance metrics used:
- Accuracy Score
- Confusion Matrix
- Classification Report


---

## Author
**AzmathBegum**

GitHub: https://github.com/AzmathBegum

---

## License
This project is open-source and available under the MIT License.

---

## Support
If you found this project useful, consider giving it a star
