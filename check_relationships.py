from neo4j import GraphDatabase

URI = "bolt+s://db-ddf138ae.databases.cognodb.com"
USERNAME = "cognodb"
PASSWORD = "d644eacf7d46bc269466006760afda65"

driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)

with driver.session() as session:
    session.run("""
        MATCH (a:Person), (b:Person)
        WHERE a.id < 99999
        AND b.id = a.id + 1
        CREATE (a)-[:KNOWS]->(b)
    """)

print("Relationships created successfully!")

driver.close()