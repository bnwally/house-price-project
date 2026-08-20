import joblib
import numpy as np
import pandas as pd
from app.core.config import settings
from app.schemas.prediction import PredictionRequest

class PricePredictor:
    def __init__(self):
        self.model = None
        self.load_model()

    def load_model(self):
        if settings.MODEL_PATH.exists():
            self.model = joblib.load(settings.MODEL_PATH)
        else:
            raise FileNotFoundError(f"Model file not found at {settings.MODEL_PATH}")

    def predict(self, request: PredictionRequest) -> float:
        # تجهيز البيانات كـ DataFrame بنفس أسماء الأعمدة المستخدمة أثناء التدريب
        input_data = pd.DataFrame([{
            "carpet_area_sqft": request.carpet_area_sqft,
            "floor_num": request.floor_num,
            "bathroom": request.bathroom,
            "balcony": request.balcony,
            "location_grouped": request.location,
            "Furnishing": request.furnishing,
            "Transaction": request.transaction,
            "Ownership": request.ownership,
            "facing": request.facing
        }])

        # توقع الـ Log ثم تحويله للسعر الفعلي
        log_pred = self.model.predict(input_data)
        price_pred = np.expm1(log_pred)[0]
        return float(price_pred)

predictor = PricePredictor()