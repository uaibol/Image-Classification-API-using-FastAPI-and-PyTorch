from fastapi import FastAPI
from app.routers import predict

app = FastAPI(title="Image Classification API")

app.include_router(predict.router)

@app.get("/")
def root():
    return {"message": "Welcome to SmartVision API"}
