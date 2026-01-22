# order_schema.py
from pydantic import BaseModel
from datetime import datetime

class OrderCreate(BaseModel):
    orderId: str
    userId: str
    units: int  # 1 unit = 2 buffalos

class OrderResponse(BaseModel):
    orderId: str
    units: int
    buffaloCount: int
    status: str
    createdAt: datetime

class AdminApproveRequest(BaseModel):
    adminId: str
    orderId: str
