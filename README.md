# Customer Intelligence Platform

An end-to-end customer churn prediction project built with Python and scikit-learn. The project takes customer account and service information, prepares the data, tunes a logistic regression classifier, evaluates its predictions, and saves the trained pipeline for reuse.

> **Project status:** The training and local inference workflow are implemented. The FastAPI service currently exposes a health endpoint; a prediction endpoint is the next API step.

## What this project does

The current workflow is designed around the IBM Telco Customer Churn dataset:

1. Load the raw CSV and convert `TotalCharges` to a numeric value.
2. Separate `Churn` as the target and remove `customerID` from the features.
3. Split the data into stratified training and test sets (80/20, `random_state=42`).
4. Preprocess the features in a scikit-learn pipeline:
   - one-hot encode categorical columns;
   - impute missing numeric values with `0`;
   - standardize numeric columns.
5. Train a logistic regression classifier.
6. Tune `classifier__C` with 5-fold `StratifiedKFold` cross-validation using churn F1-score.
7. Evaluate the selected model with accuracy, precision, recall, F1-score, and ROC-AUC.
8. Save the complete preprocessing and model pipeline to `artifacts/churn_pipeline.joblib`.

## Dataset

This project uses the [IBM Telco Customer Churn dataset](https://www.kaggle.com/datasets/blastchar/telco-customer-churn). A copy is already included at:

```text
data/raw/WA_Fn-UseC_-Telco-Customer-Churn-2.csv
```

The target column is `Churn`, with `Yes` meaning the customer churned and `No` meaning the customer stayed. `customerID` is treated as an identifier and is not used as a model feature.

## Quick start

### 1. Clone the repository

```bash
git clone https://github.com/Maaahdi-Mohseni/customer-intelligence-platform.git
cd customer-intelligence-platform
```

### 2. Create an environment and install dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On Windows PowerShell, activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Train and save the model

Run the command from the repository root:

```bash
python run_training.py
```

This creates or replaces:

```text
artifacts/churn_pipeline.joblib
```

The saved artifact contains both preprocessing and the classifier, so inference uses the same transformations as training.

## Local inference

The inference layer validates the input schema before loading the saved pipeline. It checks that:

- every required feature is present;
- no unexpected feature is supplied;
- categorical values belong to the supported values in `src/features/schema.py`;
- numeric values fall within the configured ranges.

Example:

```python
from config.paths import model_path
from src.inference.inference import run_inference

customer = {
    "gender": "Female",
    "Partner": "Yes",
    "Dependents": "No",
    "PhoneService": "Yes",
    "MultipleLines": "No",
    "InternetService": "Fiber optic",
    "OnlineSecurity": "Yes",
    "OnlineBackup": "No",
    "DeviceProtection": "Yes",
    "TechSupport": "No",
    "StreamingTV": "Yes",
    "StreamingMovies": "No",
    "Contract": "Month-to-month",
    "PaperlessBilling": "Yes",
    "PaymentMethod": "Electronic check",
    "tenure": 9,
    "MonthlyCharges": 70.5,
    "TotalCharges": 845.5,
    "SeniorCitizen": 0,
}

result = run_inference(customer, model_path)
print(result)
# {'prediction': 'Yes' or 'No', 'will_churn': True or False}
```

The model expects these 19 features: `gender`, `Partner`, `Dependents`, `PhoneService`, `MultipleLines`, `InternetService`, `OnlineSecurity`, `OnlineBackup`, `DeviceProtection`, `TechSupport`, `StreamingTV`, `StreamingMovies`, `Contract`, `PaperlessBilling`, `PaymentMethod`, `tenure`, `MonthlyCharges`, `TotalCharges`, and `SeniorCitizen`.

## API

FastAPI is included in the project dependencies. Start the current API with:

```bash
uvicorn src.api.main:app --reload
```

The current route is a simple health check:

```text
GET /
```

It returns:

```json
{"message": "Customer Intelligence Platform API is running."}
```

When the server is running, FastAPI's interactive documentation is available at `http://127.0.0.1:8000/docs`.

The inference module is ready to support a prediction route; the route itself has not yet been added.

## Project structure

```text
customer-intelligence-platform/
├── artifacts/
│   └── churn_pipeline.joblib    # Saved preprocessing + model pipeline
├── config/
│   └── paths.py                 # Project, dataset, and artifact paths
├── data/
│   └── raw/                     # Telco churn CSV
├── notebooks/
│   └── 01_data_exploration.ipynb
├── src/
│   ├── api/                     # FastAPI application
│   ├── data/                    # Data loading
│   ├── features/                # Feature schema and preprocessing
│   ├── inference/               # Validation, prediction, and responses
│   └── models/                  # Training, tuning, evaluation, persistence
├── tests/                       # Inference, validation, and path checks
├── requirements.txt
├── run_training.py              # Training entry point
├── README.md
└── .gitignore
```

## Technology

- Python
- pandas and NumPy
- scikit-learn
- FastAPI and Uvicorn
- Jupyter, Matplotlib, and Seaborn
- joblib for model persistence

## Roadmap

- Add a `POST /predict` API endpoint backed by the inference module.
- Return and persist training metrics and the selected hyperparameters.
- Add automated pytest coverage for training and evaluation.
- Add an application interface for submitting customer details and viewing predictions.
- Add packaging, Docker support, and deployment configuration.

## Contributing

1. Create a feature branch.
2. Keep reusable logic inside `src/`.
3. Update the relevant tests and documentation.
4. Open a pull request with a short description of the change.

## License

No license has been added yet. Add a license file before distributing this project or accepting external contributions.
