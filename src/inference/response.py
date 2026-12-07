"""
This module prepares the response of the prediction for UI
"""

def build_responce(prediction):
    response = {
        "prediction" : prediction ,
        "will_churn" : prediction=="Yes"
    }
    
    return response