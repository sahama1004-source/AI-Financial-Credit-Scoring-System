# AI Financial Credit Scoring System

## Project Overview
The AI Financial Credit Scoring System is a machine learning-based web application designed to predict the risk of credit default using customer financial information.

The project uses machine learning algorithms to analyze financial attributes and classify customers based on their potential credit default risk.

## Objectives
- Predict customer credit default risk using machine learning.
- Perform data preprocessing and exploratory data analysis.
- Handle imbalanced data using SMOTE.
- Compare Logistic Regression and XGBoost models.
- Develop a user-friendly web interface using Flask.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- SMOTE (imbalanced-learn)
- Flask
- HTML
- Jupyter Notebook / Google Colab

## Dataset
The project uses the Give Me Some Credit dataset from Kaggle.

Dataset Link:
https://www.kaggle.com/c/GiveMeSomeCredit/data

## Machine Learning Workflow
1. Dataset loading
2. Data preprocessing
3. Missing value handling
4. Exploratory Data Analysis (EDA)
5. Train-test splitting
6. Feature scaling
7. Handling class imbalance using SMOTE
8. Model training using Logistic Regression and XGBoost
9. Model evaluation
10. Saving the trained model and scaler
11. Flask web application integration

## Model Performance

### Logistic Regression
- Accuracy: 75.54%
- Precision: 16.98%
- Recall: 68.38%
- F1 Score: 27.21%
- ROC-AUC: 0.7951

### XGBoost
- Accuracy: 89.62%
- Precision: 32.65%
- Recall: 52.07%
- F1 Score: 40.13%
- ROC-AUC: 0.8471

XGBoost achieved better overall accuracy, precision, F1 score, and ROC-AUC on the test dataset.

## Project Structure

```text
AI_Financial_Credit_Scoring_System/
├── app.py
├── requirements.txt
├── models/
│   ├── xgboost_model.pkl
│   └── scaler.pkl
├── templates/
│   └── index.html
└── data/
    ├── cs-training.csv
    ├── cs-test.csv
    ├── sampleEntry.csv
    └── Data Dictionary.xls
```

## Installation and Execution

### 1. Clone the repository
```bash
git clone https://github.com/sahama1004-source/AI-Financial-Credit-Scoring-System.git
cd AI-Financial-Credit-Scoring-System
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Flask application
```bash
python app.py
```

### 4. Open in browser
```text
http://127.0.0.1:5000
```

## Disclaimer
This project is developed for educational and internship purposes. Its predictions are experimental and should not be used as the sole basis for real-world financial or lending decisions.

## Author
**SAHAMA BEGAM.S**  
B.E. Computer Science and Engineering  
SRM TRP Engineering College  
Anna University  
Academic Year: 2026–2027
