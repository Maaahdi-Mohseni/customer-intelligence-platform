from src.features.schema import (
    required_features , categorical_values , numerical_values
    )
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
    
    #Categorical_validation    
    invalid_values = {}
    for feature , allowed_values in categorical_values.items() :
        value = customer[feature]
        
        if value not in allowed_values :
            invalid_values[feature] = value
            
    if invalid_values:
        raise InvalidCustomerInput(
            f"Invalid categorical values: {invalid_values}"
        )
        
    #Numerical_validation
    invalid_values = {}
    for feature , limits in numerical_values.items():
        value = customer[feature]
        
        if not isinstance(value , (int , float)):
            invalid_values[feature] = value
            continue
        if value < limits["min"] or value > limits["max"]:
            invalid_values[feature] = value
        
    if invalid_values:
        raise InvalidCustomerInput(
            f"Invalid numerical values: {invalid_values}"
        )
            
    return True