from pydantic import BaseModel,Field
from datetime import datetime
import uuid

class PaymentCreate(BaseModel):
   # paymentId: str
    orderId: str
    amount: float


class PaymentResponse(BaseModel):
    #paymentId: str
    paymentId: str = Field(default_factory=lambda: str(uuid.uuid4()))
    orderId: str
    amount: float
    status: str
    paidAt: datetime
