# from datetime import datetime, timezone
# from database.neo4j import Neo4jDB
# from schema.payment_Schema import PaymentCreate, PaymentResponse

# db = Neo4jDB()

# class PaymentService:

#     def make_payment(self, payment: PaymentCreate) -> PaymentResponse:
#         query = """
#         MATCH (o:Order {orderId: $orderId})
#         MERGE (p:Payment {orderId: $orderId})
#         SET p.amount = $amount,
#             p.status = 'PAID',
#             p.paidAt = datetime($paidAt)
#         MERGE (o)-[:HAS_PAYMENT]->(p)
#         SET o.status = 'PAYMENT_DONE'
#         """

#         paid_at = datetime.now(timezone.utc)

#         db.run(query, {
#             "orderId": payment.orderId,
#             "amount": payment.amount,
#             "paidAt": paid_at.isoformat()
#         })

#         return PaymentResponse(
#             orderId=payment.orderId,
#             amount=payment.amount,
#             status="PAID",
#             paidAt=paid_at
#         )

from datetime import datetime, timezone
from database.neo4j import Neo4jDB
from schema.payment_Schema import PaymentCreate, PaymentResponse
import uuid

db = Neo4jDB()

class PaymentService:

    def make_payment(self, payment: PaymentCreate) -> PaymentResponse:
        payment_id = str(uuid.uuid4())
        paid_at = datetime.now(timezone.utc)

        query = """
        MATCH (o:Order {orderId: $orderId})
        MERGE (p:Payment {orderId: $orderId})
        SET p.paymentId = $paymentId,
            p.amount = $amount,
            p.status = 'PAID',
            p.paidAt = datetime($paidAt)
        MERGE (o)-[:HAS_PAYMENT]->(p)
        SET o.status = 'PAYMENT_DONE'
        """

        db.run(query, {
            "orderId": payment.orderId,
            "paymentId": payment_id,
            "amount": payment.amount,
            "paidAt": paid_at.isoformat()
        })

        return PaymentResponse(
            paymentId=payment_id,
            orderId=payment.orderId,
            amount=payment.amount,
            status="PAID",
            paidAt=paid_at
        )
