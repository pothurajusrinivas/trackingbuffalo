# services/order_service.py
from datetime import datetime
from database.neo4j import Neo4jDB
from schema.order_Schema import OrderCreate, OrderResponse, AdminApproveRequest

class OrderService:

    def create_order(self, order: OrderCreate) -> OrderResponse:
        buffalo_count = order.units * 2
        created_at = datetime.utcnow()

        query = """
        MATCH (u:User {userId: $userId})
        MERGE (o:Order {orderId: $orderId})
        SET o.units = $units,
            o.buffaloCount = $buffaloCount,
            o.status = 'ORDER_CREATED',
            o.createdAt = datetime($createdAt)
        MERGE (u)-[:PLACED]->(o)
        """

        Neo4jDB().run(query, {
            "orderId": order.orderId,
            "userId": order.userId,
            "units": order.units,
            "buffaloCount": buffalo_count,
            "createdAt": created_at.isoformat()
        })

        return OrderResponse(
            orderId=order.orderId,
            units=order.units,
            buffaloCount=buffalo_count,
            status="ORDER_CREATED",
            createdAt=created_at
        )

    def admin_approve(self, request: AdminApproveRequest):
        query = """
        MATCH (o:Order {orderId: $orderId})
        SET o.status = 'ADMIN_APPROVED', 
            o.adminId = $adminId
        """
        Neo4jDB().run(query, {
            "orderId": request.orderId,
            "adminId": request.adminId
        })

        return {"message": f"Order {request.orderId} approved by admin {request.adminId}"}
