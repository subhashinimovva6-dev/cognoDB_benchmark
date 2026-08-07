import neo4j
driver = neo4j.GraphDatabase.driver("bolt+s://db-ddf138ae.databases.cognodb.com", auth=("cognodb", "d644eacf7d46bc269466006760afda65"))


data = [{"id": i, "name": f"Person {i}"} for i in range(100000)]


with driver.session() as session:
    session.run(
        "UNWIND $batch AS row CREATE (:Person {id: row.id, name: row.name})", 
        batch=data
    )


print("100000 nodes created successfully!")
driver.close()