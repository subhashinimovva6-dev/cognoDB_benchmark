from neo4j import GraphDatabase

URI = "bolt+s://db-ddf138ae.databases.cognodb.com"
USERNAME = "cognodb"
PASSWORD = "d644eacf7d46bc269466006760afda65"

driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)

with driver.session() as session:

    result = session.run("""
        MATCH (n)
        RETURN count(n) AS nodes
    """)

    print("Total nodes:", result.single()["nodes"])

    result = session.run("""
        MATCH ()-[r]->()
        RETURN count(r) AS relationships
    """)

    print("Total relationships:",
          result.single()["relationships"])

driver.close()