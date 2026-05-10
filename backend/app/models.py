from pydantic import BaseModel
from datetime import datetime

class EnergyConsumptionData(BaseModel):
    timestamp: datetime
    device_id: str
    location: str
    usage_kwh: float

    class Config:
        orm_mode = True
