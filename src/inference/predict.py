"""
This module serves as a predictor for user input
"""
import pandas as pd

def predict_customer(customer,pipeline):
    customer_df = pd.DataFrame([customer])
    
    prediction = pipeline.predict((customer_df))
    
    return prediction[0]