from fastapi import APIRouter, UploadFile, File
from app.ml_model import predict_image

router = APIRouter(prefix="/predict", tags=["Predict"])

@router.post("/")
async def predict(file: UploadFile = File(...)):
    image_bytes = await file.read()
    prediction = predict_image(image_bytes)
    return {"predicted_class": int(prediction)}
