from pydantic import BaseModel

class EnergyConsumptionDataSchema(BaseModel):
    timestamp: str
    device_id: str
    location: str
    usage_kwh: float

class EnergyEfficiencyResponse(BaseModel):
    device_id: str
    efficiency_ratio: float
    timestamp: str
