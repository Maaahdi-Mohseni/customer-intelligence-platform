"""
This module tests the quality of api module.
"""
from fastapi.testclient import TestClient
from src.api.main import app



def test_predict_success(client,valid_customer):
    response = client.post(
        "/predict",
        json = valid_customer
    )
    
    assert response.status_code == 200
        
        
def test_predict_invalid_input(client,valid_customer):
    invalid_customer = valid_customer.copy()
    invalid_customer["Partner"] = "Maybe"
    
    response = client.post(
        "/predict",
        json = invalid_customer
    )
    assert response.status_code == 422
        
        
def test_predict_internal_error(monkeypatch,client,valid_customer):
    def fail_inference(customer,pipeline):
        raise RuntimeError("Simulated internal error")
    
    monkeypatch.setattr(
        "src.api.main.run_inference",
        fail_inference
    )
    
    response = client.post(
        "/predict",
        json = valid_customer
    )
    
    assert response.status_code == 500
    assert response.json()['detail'] == "Internal server error"
        

def test_predict_pydantic_error(client,valid_customer):
    invalid_customer = valid_customer.copy()
    invalid_customer["tenure"] = "twelve"
    
    response = client.post(
        "/predict",
        json = invalid_customer
    )
    
    assert response.status_code == 422
        

def test_predict_missing_field(client,valid_customer):
    invalid_customer = valid_customer.copy()
    invalid_customer.pop("gender")
    
    response = client.post(
        "/predict",
        json = invalid_customer
    )
    
    assert response.status_code == 422