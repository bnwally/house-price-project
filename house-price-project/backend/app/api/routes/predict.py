from fastapi import APIRouter, HTTPException
from app.schemas.prediction import PredictionRequest, PredictionResponse
from app.services.predictor import predictor

router = APIRouter()

@router.post("/predict", response_model=PredictionResponse)
def predict_house_price(data: PredictionRequest):
    try:
        price = predictor.predict(data)
        return PredictionResponse(predicted_price=price)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))