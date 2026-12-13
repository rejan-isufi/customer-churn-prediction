# Customer Churn Prediction

A machine learning application designed to predict whether customers are likely to discontinue using a company's services based on their characteristics and behavior.

## Features

- Customer data preprocessing
- Missing-value handling
- Categorical feature encoding
- Logistic Regression classification
- Random Forest classification
- Cross-validation and model selection
- Interactive customer churn prediction
- Model performance evaluation

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit

## Dataset

[IBM Telco Customer Churn](https://github.com/IBM/telco-customer-churn-on-icp4d)

The dataset contains customer information such as tenure, monthly charges, contract type, internet service and churn status.

## Project Workflow

1. Import and clean customer data.
2. Separate features and target variables.
3. Split the dataset into training and testing sets.
4. Apply feature preprocessing.
5. Train and compare classification models.
6. Evaluate model performance.
7. Predict customer churn probability.

## Evaluation Metrics

- Precision
- Recall
- F1-Score
- ROC-AUC
- Confusion Matrix

## Installation

Use Python 3.11 or 3.12. Clone the repository and create a virtual environment (macOS/Linux):

```bash
git clone https://github.com/rejan-isufi/customer-churn-prediction.git
cd customer-churn-prediction
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```

## Input and evaluation

The default demonstration is synthetic. For real-data analysis upload a Telco CSV containing `tenure`, `MonthlyCharges`, `TotalCharges`, `Contract`, `InternetService` and `Churn` (Yes/No). Provide at least 50 records and 10 examples per class. Preprocessing is fitted inside training pipelines, model selection uses training cross-validation ROC-AUC, and the held-out split is evaluated separately. The interactive probability is an educational estimate; no real-data performance is claimed.

## Repository structure

| File | Purpose |
| --- | --- |
| `app.py` | Main application |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Excludes local environments, data and secrets |
| `tests/test_smoke.py` | Basic automated smoke tests |
| `.github/workflows/tests.yml` | GitHub Actions test workflow |

## Testing

```bash
python -m unittest discover -s tests -v
```

The [Actions tab](https://github.com/rejan-isufi/customer-churn-prediction/actions) shows automated test runs. Smoke tests check basic behavior, not production readiness.

## Future Improvements

- Hyperparameter tuning
- Probability calibration
- Feature importance analysis
- Model persistence
- Cloud deployment

## Project Status

AI-assisted learning project. Real-data evaluation and end-to-end testing are pending. The model is not validated for business decisions.

## Author

Rejan Isufi | Data Science & Artificial Intelligence Student

[GitHub Profile](https://github.com/rejan-isufi)
