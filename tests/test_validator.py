from src.inference.validator import validate_customer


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
    "tenure": 12,
    "MonthlyCharges": 70.5,
    "TotalCharges": 845.5,
    "SeniorCitizen": 0,
    # "CustomFeature": "UnexpectedValue"  # This is an unexpected feature
}

validate_customer(customer)  # This should raise an InvalidCustomerInput exception due to missing features
