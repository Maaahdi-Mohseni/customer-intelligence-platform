from src.models.persistence import load_model
from src.inference.predict import predict_customer
from src.inference.validator import validate_customer

def run_inference(customer,model_path):
    validate_customer(customer)
    
    pipeline = load_model(model_path)
    
    prediction = predict_customer(customer , pipeline)
    
    return prediction