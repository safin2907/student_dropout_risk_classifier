# Student Dropout Risk Classifier

An end-to-end machine learning application for predicting student dropout risk using academic, demographic, financial, and behavioral indicators. The project combines data preprocessing, machine learning model development, model evaluation, and a FastAPI-powered interactive dashboard.

## Live Demo

**Deployed Application:** [View Live Dashboard](https://vercel.com/saph1/student-dropout-risk-classifier-955v/HyVAGfnYg7FvcjThfzubPrP7gE8U)

## Project Overview

Student dropout is a significant challenge for educational institutions. Identifying students who may be at risk of dropping out can help institutions take proactive measures and provide timely academic support.

This project develops a binary classification system that predicts whether a student is at risk of dropping out based on multiple student-related indicators.

The application provides an interactive dashboard where users can explore dataset statistics, examine feature importance, compare machine learning models, and generate dropout risk predictions.

## Key Features

- **End-to-End ML Pipeline:** Data preprocessing, feature engineering, model training, and evaluation.
- **Multiple Classification Models:** Logistic Regression, Decision Tree, Random Forest, XGBoost, and LightGBM.
- **Model Evaluation:** Comparative evaluation using classification performance metrics.
- **Feature Importance Analysis:** Identifies factors contributing to dropout predictions.
- **Interactive Dashboard:** Visualizes dataset statistics, model performance, and feature importance.
- **REST API:** FastAPI backend for model inference.
- **Cloud Deployment:** Deployed using Vercel.

## Dataset

The project uses a synthetic student dropout risk dataset containing 100,000 student records.

The dataset includes academic, demographic, financial, and behavioral indicators.

| Category | Features |
|---|---|
| Demographic | Age, gender, nationality, disability status |
| Financial | Family income level, scholarship status, tuition payment status |
| Academic | Admission grade, previous qualification grade, GPA, semester |
| Academic Performance | Units enrolled, units passed, units failed |
| Engagement | Attendance rate, LMS logins, library visits |
| Behavioral | Weekly work hours, missed deadlines, extracurricular activities |
| Wellbeing | Stress level, mental health support, satisfaction score, sleep hours |

**Target variable:** `dropout`

- `0` — Student does not drop out
- `1` — Student drops out

Dataset distribution:

- Total records: 100,000
- Non-dropout: 67,996 (67.996%)
- Dropout: 32,004 (32.004%)

## Machine Learning Workflow

### 1. Data Preprocessing

- Data cleaning and validation
- Categorical feature encoding
- Feature selection
- Preparation of training and testing datasets
- Stratified data splitting

### 2. Model Development

The following classification algorithms were implemented and evaluated:

| Model | Purpose |
|---|---|
| Logistic Regression | Baseline classification model |
| Decision Tree | Non-linear classification |
| Random Forest | Ensemble-based classification |
| XGBoost | Gradient boosting |
| LightGBM | Efficient gradient boosting |

### 3. Model Evaluation

Models were compared using classification metrics, including:

- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC
- Precision-Recall AUC

The project also includes feature importance analysis to investigate which student-related indicators contribute most to model predictions.

Evaluation results are available in `results/model_comparison_results.csv`.

## Technology Stack

| Area | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn, XGBoost, LightGBM |
| Model Serialization | Joblib |
| Backend | FastAPI |
| Frontend | HTML, CSS, JavaScript |
| Data Visualization | Chart.js |
| Development | Jupyter Notebook |
| Deployment | Vercel |
| Version Control | Git, GitHub |

## Project Structure

```text
student_dropout_risk_classifier/
│
├── app/
│   ├── main.py
│   └── static/
│       ├── index.html
│       ├── script.js
│       └── style.css
│
├── data/
│   ├── cleaned_dataset.csv
│   └── student_dropout_risk_2026.csv
│
├── ml/
│   ├── preprocessing.ipynb
│   └── training.ipynb
│
├── results/
│   ├── feature_importance.csv
│   └── model_comparison_results.csv
│
├── saved_models/
│   ├── best_dropout_model.joblib
│   ├── decision_tree.joblib
│   ├── feature_names.joblib
│   ├── logistic_regression.joblib
│   ├── xgboost.joblib
│   └── lightgbm.joblib
│
├── .gitignore
├── .python-version
└── requirements.txt
```

## Installation and Setup

### Prerequisites

- Python 3.12 or compatible version
- Git
- pip

### 1. Clone the Repository

```bash
git clone https://github.com/safin2907/student_dropout_risk_classifier.git
```

```bash
cd student_dropout_risk_classifier
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

From the project root:

```bash
uvicorn app.main:app --reload
```

### 5. Access the Dashboard

Open:

```text
http://127.0.0.1:8000
```

FastAPI API documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Serves the dashboard |
| `/api/health` | GET | Checks API health |
| `/api/metrics` | GET | Retrieves model comparison metrics |
| `/api/importance` | GET | Retrieves feature importance |
| `/api/statistics` | GET | Retrieves dataset statistics |
| `/api/features` | GET | Retrieves prediction feature information |
| `/api/predict` | POST | Generates a dropout prediction |

Interactive API documentation is available through the `/docs` endpoint.

## Deployment

The application is deployed on Vercel using its FastAPI support.

To access the deployed application:

- **Dashboard:** (https://vercel.com/saph1/student-dropout-risk-classifier-955v/HyVAGfnYg7FvcjThfzubPrP7gE8U)
- 
## Future Improvements

- Add model monitoring and prediction logging.
- Implement automated model retraining.
- Introduce explainable AI using SHAP.
- Improve prediction confidence and risk-level interpretation.
- Integrate a persistent database for prediction records.
- Develop an automated data ingestion pipeline.
- Implement model versioning and experiment tracking.

## Disclaimer

This project is intended for educational and research purposes. Predictions should not be treated as definitive judgments about individual students. Any real-world implementation should involve appropriate validation, fairness assessment, privacy safeguards, and human oversight.

## Author

**Safin Siddiqua**

Software Engineering Undergraduate | Data Science

GitHub: [@safin2907](https://github.com/safin2907)

---

If you find this project interesting, consider giving the repository a star.
