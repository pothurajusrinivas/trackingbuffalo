# from datetime import datetime
# from database.neo4j import Neo4jDB
# from schema.stage_Schema import TrackStageRequest, TrackStageResponse

# db = Neo4jDB()

# class StageService:

#     def move_stage(self, request: TrackStageRequest) -> TrackStageResponse:
#         status = request.status.upper()

#         # 1️⃣ Check order exists
#         result = db.run(
#             "MATCH (o:Order {orderId: $orderId}) RETURN o.status AS status",
#             {"orderId": request.orderId}
#         )

#         if not result:
#             return TrackStageResponse(message="Invalid orderId")

#         # 2️⃣ MARKET
#         if status == "MARKET":
#             db.run(
#                 """
#                 MATCH (o:Order {orderId: $orderId})
#                 CREATE (:MarketStage {enteredAt: datetime($time)})
#                 SET o.status = 'MARKET'
#                 """,
#                 {"orderId": request.orderId, "time": datetime.utcnow().isoformat()}
#             )
#             return TrackStageResponse(message="Order moved to market")

#         # 3️⃣ QUARANTINE
#         if status == "QUARANTINE":
#             db.run(
#                 """
#                 MATCH (o:Order {orderId: $orderId})
#                 CREATE (:QuarantineStage {enteredAt: datetime($time)})
#                 SET o.status = 'QUARANTINE'
#                 """,
#                 {"orderId": request.orderId, "time": datetime.utcnow().isoformat()}
#             )
#             return TrackStageResponse(message="Order moved to quarantine")

#         # 4️⃣ IN_TRANSIT
#         if status == "IN_TRANSIT":
#             db.run(
#                 """
#                 MATCH (o:Order {orderId: $orderId})
#                 CREATE (:TransitStage {startedAt: datetime($time)})
#                 SET o.status = 'IN_TRANSIT'
#                 """,
#                 {"orderId": request.orderId, "time": datetime.utcnow().isoformat()}
#             )
#             return TrackStageResponse(message="Order is in transit")

#         # 5️⃣ DELIVERED
#         if status == "DELIVERED":
#             db.run(
#                 """
#                 MATCH (o:Order {orderId: $orderId})
#                 CREATE (:FarmLocationStage {deliveredAt: datetime($time)})
#                 SET o.status = 'DELIVERED'
#                 """,
#                 {"orderId": request.orderId, "time": datetime.utcnow().isoformat()}
#             )
#             return TrackStageResponse(message="Order delivered successfully")

#         return TrackStageResponse(message="Invalid status")


from datetime import datetime
from database.neo4j import Neo4jDB
from schema.stage_Schema import TrackStageRequest, TrackStageResponse

db = Neo4jDB()

class StageService:

    def move_stage(self, request: TrackStageRequest) -> TrackStageResponse:
        order_id = request.orderId
        requested_status = request.status.upper() if request.status else None

        # 1️⃣ Fetch current order status from DB
        result = db.run(
            "MATCH (o:Order {orderId: $orderId}) RETURN o.status AS status",
            {"orderId": order_id}
        )

        if not result:
            return TrackStageResponse(message="Invalid orderId")

        # Neo4j result may be list of records, get first
        current_status = result[0]["status"] if result else None

        # 2️⃣ If user provides a status, update the stage
        if requested_status:
            # Map of stage creation queries
            stage_queries = {
                "MARKET": """
                    MATCH (o:Order {orderId: $orderId})
                    CREATE (:MarketStage {enteredAt: datetime($time)})
                    SET o.status = 'MARKET'
                """,
                "QUARANTINE": """
                    MATCH (o:Order {orderId: $orderId})
                    CREATE (:QuarantineStage {enteredAt: datetime($time)})
                    SET o.status = 'QUARANTINE'
                """,
                "IN_TRANSIT": """
                    MATCH (o:Order {orderId: $orderId})
                    CREATE (:TransitStage {startedAt: datetime($time)})
                    SET o.status = 'IN_TRANSIT'
                """,
                "DELIVERED": """
                    MATCH (o:Order {orderId: $orderId})
                    CREATE (:FarmLocationStage {deliveredAt: datetime($time)})
                    SET o.status = 'DELIVERED'
                """
            }

            if requested_status in stage_queries:
                db.run(stage_queries[requested_status], {"orderId": order_id, "time": datetime.utcnow().isoformat()})
                current_status = requested_status
            else:
                return TrackStageResponse(message="Invalid status provided")

        # 3️⃣ Return current status
        current_status_text = current_status if current_status else "Order created but not yet started"
        return TrackStageResponse(message=f"Current order is in : {current_status_text}")
