from fastapi import APIRouter

from services.user_service import UserService
from services.order_service import OrderService
from services.payment_service import PaymentService
from services.stage_service import StageService

from schema.user_schema import UserCreate, UserResponse
from schema.order_Schema import OrderCreate, OrderResponse, AdminApproveRequest
from schema.payment_Schema import PaymentCreate, PaymentResponse
from schema.stage_Schema import TrackStageRequest, TrackStageResponse

router = APIRouter(prefix="/buffalo", tags=["Buffalo Management"])

user_service = UserService()
order_service = OrderService()
payment_service = PaymentService()
stage_service = StageService()

# ---------------- USER ----------------
@router.post("/users", response_model=UserResponse)
def create_user(user: UserCreate):
    return user_service.create_user(user)
# ---------------- ORDER ----------------
@router.post("/orders", response_model=OrderResponse)
def create_order(order: OrderCreate):
    return order_service.create_order(order)

# ---------------- PAYMENT ----------------
@router.post("/payments", response_model=PaymentResponse)
def make_payment(payment: PaymentCreate):
    return payment_service.make_payment(payment)

# ---------------- ADMIN APPROVAL ----------------
@router.post("/admin/approve")
def admin_approve(request: AdminApproveRequest):
    return order_service.admin_approve(request)


# @router.post("/track-stage", response_model=TrackStageResponse)
# def track_stage(request: TrackStageRequest):
#     return stage_service.move_stage(request)

@router.post("/track-stage", response_model=TrackStageResponse)
def track_stage(request: TrackStageRequest):
    return stage_service.move_stage(request)
# # ---------------- MARKET ----------------
# @router.post("/market")
# def move_to_market(stage: MarketStage):
#     return stage_service.move_to_market(stage)

# # ---------------- QUARANTINE ----------------
# @router.post("/quarantine")
# def move_to_quarantine(stage: QuarantineStage):
#     return stage_service.move_to_quarantine(stage)

# # ---------------- TRANSIT ----------------
# @router.post("/transit")
# def start_transit(stage: TransitStage):
#     return stage_service.start_transit(stage)

# # ---------------- FARM LOCATION ----------------
# @router.post("/farm")
# def deliver_to_farm(stage: FarmLocationStage):
#     return stage_service.deliver_to_farm(stage)

# # ---------------- TRACK ORDER ----------------
# @router.get("/track/{order_id}")
# def track_order(order_id: str):
#     return stage_service.track_order(order_id)
