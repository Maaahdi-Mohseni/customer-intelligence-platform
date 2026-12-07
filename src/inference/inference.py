from src.inference.predict import predict_customer
from src.inference.validator import validate_customer
from src.inference.response import build_responce

def run_inference(customer,pipeline):
    validate_customer(customer)
    
    prediction = predict_customer(customer , pipeline)
    
    response = build_responce(prediction)
    
    return response