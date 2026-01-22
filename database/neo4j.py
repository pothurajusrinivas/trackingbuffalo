# from neo4j import GraphDatabase

# URI = "bolt://localhost:7687"
# USERNAME = "neo4j"
# PASSWORD = "Srinu@123"


# class Neo4jDB:
#     _driver = None

#     @classmethod
#     def get_driver(cls):
#         if cls._driver is None:
#             cls._driver = GraphDatabase.driver(
#                 URI,
#                 auth=(USERNAME, PASSWORD)
#             )
#         return cls._driver

#     @classmethod
#     def close_driver(cls):
#         if cls._driver:
#             cls._driver.close()
#             cls._driver = None

#     @classmethod
#     def run(cls, query: str, params: dict = None):
#         driver = cls.get_driver()
#         with driver.session() as session:
#             return session.run(query, params or {})

from neo4j import GraphDatabase

URI = "bolt://localhost:7687"
USERNAME = "neo4j"
PASSWORD = "Srinu@123"

class Neo4jDB:
    _driver = None

    @classmethod
    def get_driver(cls):
        if cls._driver is None:
            cls._driver = GraphDatabase.driver(URI, auth=(USERNAME, PASSWORD))
        return cls._driver

    @classmethod
    def close_driver(cls):
        if cls._driver:
            cls._driver.close()
            cls._driver = None

    @classmethod
    def run(cls, query: str, params: dict = None):
        driver = cls.get_driver()
        with driver.session() as session:
            # ✅ Fetch all records BEFORE session closes
            result = session.run(query, params or {})
            return [record for record in result]  # return list of records
