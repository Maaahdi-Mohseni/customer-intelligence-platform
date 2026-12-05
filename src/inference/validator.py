from src.features.schema import required_features
from src.inference.exceptions import InvalidCustomerInput

def validate_customer(customer):
    
    #Making sure input type is dict
    if not isinstance(customer , dict):
        raise InvalidCustomerInput(
            "Customer input must be a dictionary"
        )
    #Looking for missing features in the customer input    
    missing_features = set(required_features) - set(customer.keys())
    if missing_features:
        raise InvalidCustomerInput(
            f"Missing required features: {sorted(missing_features)}"
        )
    
    #Looking for unexpected features in the customer input
    extra_features = set(customer.keys()) - set(required_features)
    if extra_features:
        raise InvalidCustomerInput(
            f"Unexpected features: {sorted(extra_features)}"
        )
            
    return True