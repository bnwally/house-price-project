from pydantic import BaseModel, Field

class PredictionRequest(BaseModel):
    location: str = Field(..., example="other")
    carpet_area_sqft: float = Field(..., gt=0, example=1200.0)
    floor_num: int = Field(default=1, example=3)
    bathroom: int = Field(default=2, ge=0, example=2)
    balcony: int = Field(default=0, ge=0, example=1)
    furnishing: str = Field(default="Unfurnished", example="Furnished")
    transaction: str = Field(default="Resale", example="Resale")
    ownership: str = Field(default="Freehold", example="Freehold")
    facing: str = Field(default="North", example="North")

class PredictionResponse(BaseModel):
    predicted_price: float