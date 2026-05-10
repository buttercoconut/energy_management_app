from fastapi import APIRouter, Depends
from typing import List
from .models import EnergyConsumptionData
from .schemas import EnergyConsumptionDataSchema, EnergyEfficiencyResponse
from .services import calculate_efficiency

router = APIRouter(prefix="/api/energy", tags=["energy"])

@router.post("/consumption", response_model=List[EnergyConsumptionDataSchema])
async def record_consumption(data: List[EnergyConsumptionData]):
    # Persist to in-memory store
    for record in data:
        store.append(record)
    return data

@router.get("/efficiency", response_model=List[EnergyEfficiencyResponse])
async def get_efficiency():
    return await calculate_efficiency()
