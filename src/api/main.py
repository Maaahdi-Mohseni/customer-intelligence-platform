from fastapi import FastAPI
from pydantic import BaseModel
from src.inference.inference import run_inference
from config.paths import model_path
from contextlib import asynccontextmanager
from src.models.persistence import load_model

@asynccontextmanager
async def lifespan(app:FastAPI):
    pipeline = load_model(model_path)
    app.state.pipeline = pipeline
    
    yield


app = FastAPI(lifespan=lifespan)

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
    
    result = run_inference(customer_data , app.state.pipeline)
    
    return result
