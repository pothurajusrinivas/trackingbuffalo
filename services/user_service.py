
# from datetime import datetime
# from database.neo4j  import Neo4jDB
# from schema.user_schema import UserCreate, UserResponse


# db = Neo4jDB()

# class UserService:

#     def create_user(self, user: UserCreate) -> UserResponse:
       
#         query = """
#         MERGE (u:User {userId: $userId})
#         SET u.username = $username,
#             u.phone = $phone,
#             u.address = $address,
#             u.createdAt = datetime($createdAt)
         
#         RETURN u
#         """

#         db.run(query, {
#             "userId": user.userId,
#             "username": user.username,
#             "phone": user.phone,
#             "address": user.address,
#             "createdAt": datetime.utcnow().isoformat()
           
#         })

#         return UserResponse(**user.dict(), createdAt=datetime.utcnow())


from datetime import datetime, timezone
import uuid
from database.neo4j import Neo4jDB
from schema.user_schema import UserCreate, UserResponse

db = Neo4jDB()

class UserService:

    def create_user(self, user: UserCreate) -> UserResponse:
        #  Generate orderId
        order_id = f"ORD-{uuid.uuid4().hex[:8].upper()}"

        query = """
        MERGE (u:User {userId: $userId})
        SET u.username = $username,
            u.phone = $phone,
            u.address = $address,
            u.createdAt = datetime($createdAt)
        WITH u
        CREATE (o:Order {orderId: $orderId, createdAt: datetime($createdAt)})
        CREATE (u)-[:PLACED]->(o)
        RETURN u, o
        """

        db.run(query, {
            "userId": user.userId,
            "username": user.username,
            "phone": user.phone,
            "address": user.address,
            "createdAt": datetime.now(timezone.utc).isoformat(),
            "orderId": order_id
        })

        return UserResponse(
            **user.dict(),
            createdAt=datetime.now(timezone.utc),
            orderId=order_id
        )
