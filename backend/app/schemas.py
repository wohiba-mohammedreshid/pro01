from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class Read(BaseModel):
    tag_id: str
    rssi: Optional[int]
    ts: Optional[datetime]

class Telemetry(BaseModel):
    gateway_id: str
    facility_id: str
    reads: List[Read]
