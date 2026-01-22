from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
import uuid

class UserCreate(BaseModel):
    userId: str
    username: str
    phone: str
    address: str
    


class UserResponse(UserCreate):
    createdAt: datetime
    orderId: str = Field(default_factory=lambda: str(uuid.uuid4()))


class AdminApproveRequest(BaseModel):
    adminId: str
    orderId: str


class AdminResponse(BaseModel):
    adminId: str
    name: Optional[str] = None
