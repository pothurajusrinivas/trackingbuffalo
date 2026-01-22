from pydantic import BaseModel
from typing import Optional
# class TrackStageRequest(BaseModel):
#     orderId: str
#     status: Optional[str] = None    # MARKET / QUARANTINE / IN_TRANSIT / DELIVERED


# class TrackStageResponse(BaseModel):
#     message: str
class TrackStageRequest(BaseModel):
    orderId: str
    status: Optional[str] = None   # Optional, can be MARKET, QUARANTINE, IN_TRANSIT, DELIVERED

class TrackStageResponse(BaseModel):
    message: str