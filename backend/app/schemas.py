
from pydantic import BaseModel, Field
from typing import Literal

class DeliveryRequest(BaseModel):

    distance: float = Field(gt=0, le=100)

    weight: float = Field(gt=0, le=500)

    vehicle: Literal["bike", "auto", "van"]

    traffic: Literal["low", "medium", "high"]

    weather: Literal["clear", "rainy"]