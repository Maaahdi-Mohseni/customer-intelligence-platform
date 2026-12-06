from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Customer Intelligence Platform API is running."}