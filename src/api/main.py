from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import HTTPException
from src.inference.exceptions import InvalidCustomerInput
from src.inference.inference import run_inference
from config.paths import model_path
from contextlib import asynccontextmanager
from src.models.persistence import load_model
import logging

@asynccontextmanager
async def lifespan(app:FastAPI):
    pipeline = load_model(model_path)
    app.state.pipeline = pipeline
    
    yield


app = FastAPI(lifespan=lifespan)
logger = logging.getLogger(__name__)

class CustomerInput(BaseModel):
    gender : str
    Partner : str
    Dependents : str
    tenure : int
    PhoneService : str
    MultipleLines : str
    InternetService : str
    OnlineSecurity : str
    OnlineBackup : str
    DeviceProtection : str
    TechSupport : str
    StreamingTV : str
    StreamingMovies : str
    Contract : str
    PaperlessBilling : str
    PaymentMethod : str
    MonthlyCharges : float
    TotalCharges : float
    SeniorCitizen : int

@app.post("/predict")
def predict(customer: CustomerInput):
    customer_data = customer.model_dump()
    
    try:
        result = run_inference(customer_data , app.state.pipeline)
    except InvalidCustomerInput as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )
    except Exception :
        logger.exception("Unexpected error during prediction")
        
        raise HTTPException(
            status_code=500,
            detail="Internal server error"
        )
    
    return result
