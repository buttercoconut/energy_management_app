import asyncio
from datetime import datetime, timedelta
from typing import List
from .models import EnergyConsumptionData
from .schemas import EnergyEfficiencyResponse

# Dummy in-memory store
store: List[EnergyConsumptionData] = []

async def calculate_efficiency() -> List[EnergyEfficiencyResponse]:
    # Group by device and compute average usage over last hour
    now = datetime.utcnow()
    one_hour_ago = now - timedelta(hours=1)
    device_usage = {}
    for record in store:
        if record.timestamp < one_hour_ago:
            continue
        device_usage.setdefault(record.device_id, 0.0)
        device_usage[record.device_id] += record.usage_kwh
    responses = []
    for device_id, total_usage in device_usage.items():
        # Dummy efficiency: lower usage => higher efficiency
        efficiency_ratio = max(0.0, 1.0 - total_usage / 100.0)
        responses.append(EnergyEfficiencyResponse(
            device_id=device_id,
            efficiency_ratio=efficiency_ratio,
            timestamp=now.isoformat()
        ))
    return responses

# Hook to add data to store
async def add_record(record: EnergyConsumptionData):
    store.append(record)
    # Keep only last 24h
    cutoff = datetime.utcnow() - timedelta(days=1)
    while store and store[0].timestamp < cutoff:
        store.pop(0)

# Simulate periodic data ingestion
async def ingest_simulation():
    while True:
        await asyncio.sleep(5)
        record = EnergyConsumptionData(
            timestamp=datetime.utcnow(),
            device_id="device-1",
            location="Building A",
            usage_kwh=5.0
        )
        await add_record(record)

# Start background task
asyncio.create_task(ingest_simulation())
