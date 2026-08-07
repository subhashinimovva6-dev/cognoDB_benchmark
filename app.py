from neo4j import GraphDatabase

URI = "bolt+s://db-ddf138ae.databases.cognodb.com"
USERNAME = "cogndb"
PASSWORD = "d644eacf7d46bc269466006760afda65"

driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)

print("Connection code added successfully!")