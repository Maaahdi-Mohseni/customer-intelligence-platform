import pytest
from fastapi.testclient import TestClient
from src.api.main import app

@pytest.fixture
def valid_customer():
    return {
        "gender": "Female",
        "Partner": "Yes",
        "Dependents": "No",
        "tenure": 12,
        "PhoneService": "Yes",
        "MultipleLines": "No",
        "InternetService": "DSL",
        "OnlineSecurity": "No",
        "OnlineBackup": "Yes",
        "DeviceProtection": "Yes",
        "TechSupport": "No",
        "StreamingTV": "No",
        "StreamingMovies": "No",
        "Contract": "Month-to-month",
        "PaperlessBilling": "Yes",
        "PaymentMethod": "Mailed check",
        "MonthlyCharges": 70.5,
        "TotalCharges": 845.0,
        "SeniorCitizen": 0
    }
    
@pytest.fixture
def client():
    with TestClient(app) as client:
        yield client