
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

```bash
pip install pandas numpy scikit-learn streamlit
```

## Run the Application

```bash
streamlit run app.py
```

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
