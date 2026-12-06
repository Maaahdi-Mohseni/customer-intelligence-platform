from src.inference.inference import run_inference
from config.paths import model_path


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
    # "CustomFeature": "UnexpectedValue"  # This is an unexpected feature
}

prediction = run_inference(customer,model_path)
print(prediction)