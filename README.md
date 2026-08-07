# Graph Database Cloud Benchmarking

## Overview

This project benchmarks **CognoDB Cloud** using Python and the official Neo4j driver. The benchmark measures graph database performance by executing common graph operations such as data loading, traversal queries, and aggregation queries.

The objective is to provide a simple, reproducible benchmarking workflow that can be extended to compare multiple graph database platforms under similar conditions.

---

## Technologies Used

* Python 3
* Neo4j Python Driver
* CognoDB Cloud
* Cypher Query Language
* python-dotenv

---

## Project Structure

```text
Graph_Database_Benchmark/
│
├── data/
├── results/
├── loader.py
├── benchmark.py
├── run_all.py
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

---

## Dataset

A sample graph dataset is used for benchmarking graph operations.

The benchmark creates graph nodes and relationships and measures execution time for common graph queries.

---

## Benchmark Workloads

The following workloads are executed:

* Data Loading
* 1-Hop Traversal
* 2-Hop Traversal
* Aggregation Query (COUNT)

Each query execution time is measured in milliseconds.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/subhashinimovva6-dev/cognoDB_benchmark.git
```

Install the required packages:

```bash
pip install -r requirements.txt
```

---

## Configuration

Create a `.env` file with your CognoDB credentials:

```env
NEO4J_URI=bolt+s://YOUR_INSTANCE_ID.databases.cognodb.cloud
NEO4J_USERNAME=cognodb
NEO4J_PASSWORD=YOUR_PASSWORD
```

**Do not commit the `.env` file to GitHub.**

---

## Running the Benchmark

Run the complete benchmark:

```bash
python run_all.py
```

Or run individual scripts:

```bash
python loader.py
```

```bash
python benchmark.py
```

---

## Metrics

The benchmark records:

* Data loading time
* 1-hop traversal latency
* 2-hop traversal latency
* Aggregation query latency

---

## Results

Results are displayed in the terminal after benchmark execution.

Example:

| Metric            | Result                    |
| ----------------- | ------------------------- |
| Load Time         | Measured during execution |
| 1-Hop Traversal   | Measured during execution |
| 2-Hop Traversal   | Measured during execution |
| Aggregation Query | Measured during execution |

---

## Limitations

* Free-tier cloud resources may affect performance.
* Network latency can influence query execution time.
* Results may vary depending on system load.

---

## Conclusion

This project demonstrates a simple and reproducible approach for benchmarking graph database operations using CognoDB Cloud. The project can be extended with larger datasets, additional graph databases, and more advanced benchmarking workloads.
