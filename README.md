# ✈️ OpenSky Flight Data Pipeline

### Real-Time Flight Data Ingestion using PySpark, Databricks & Spark Declarative Pipelines

A Data Engineering project that ingests real-time aircraft tracking data from the **OpenSky Network** and processes it using **Apache Spark, PySpark, and Databricks Lakeflow Spark Declarative Pipelines**.

The pipeline uses streaming ingestion, data quality expectations, SQL-based transformations, and secure API credential management.

**GitHub Repository:** https://github.com/ohdudeee/OpenSky-Flight-Pipeline

---

## 🚀 Project Overview

This project demonstrates how to build and deploy a streaming data pipeline that continuously collects aircraft position data from the OpenSky Network.

The pipeline:

1. Connects to the OpenSky Network through a custom PySpark data source.
2. Ingests live aircraft data using Spark Structured Streaming.
3. Applies data quality expectations to validate incoming records.
4. Creates a streaming table to store ingested flight data.
5. Creates a SQL materialized view for aggregated flight statistics.
6. Uses Databricks Asset Bundles to manage and deploy pipeline resources.

---

## 🏗️ Architecture

```text
       OpenSky Network API
                |
                v
       Custom PySpark Data Source
                |
                v
       Spark Structured Streaming
                |
                v
       Data Quality Expectations
                |
                v
       Streaming Table
       ingest_flights
                |
                v
       SQL Transformation
                |
                v
       Materialized View
       flight_stats
                |
                v
       Databricks Unity Catalog
```

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python, SQL |
| Big Data | Apache Spark, PySpark |
| Data Engineering | Spark Declarative Pipelines |
| Streaming | Spark Structured Streaming |
| Platform | Databricks Free Edition |
| Data Source | OpenSky Network |
| Deployment | Databricks Asset Bundles |
| Security | Databricks Secret Scopes |
| Version Control | Git, GitHub |

---

## ⚙️ Pipeline Implementation

### 1. Data Ingestion

- Connected to the OpenSky Network using the custom `OpenSkyDataSource`.
- Registered the data source with Spark.
- Used `spark.readStream` to ingest streaming aircraft data.
- Configured the ingestion region as `EUROPE`.
- Configured an ingestion interval of 5.

**Output:** `ingest_flights`

### 2. Data Quality

Implemented data quality expectations using PySpark Declarative Pipelines:

| Expectation | Validation |
|---|---|
| `valid_aircraft_id` | `icao24 IS NOT NULL` |
| `valid_ingestion_time` | `time_ingest IS NOT NULL` |

Used `@dp.expect_or_drop` to exclude records that fail these validation rules.

### 3. SQL Transformation

Created a SQL materialized view named `flight_stats` to calculate aggregated flight statistics, including:

- Total number of events.
- Number of unique aircraft.
- Maximum vertical ascent rate.
- Minimum vertical rate.
- Maximum aircraft speed.
- Maximum recorded altitude.
- Observation duration.

### 4. Secure Credential Management

Used Databricks Secret Scopes to securely store OpenSky API credentials.

The pipeline retrieves credentials at runtime rather than hardcoding sensitive values in the source code.

### 5. Deployment

Used Databricks Asset Bundles to validate and deploy pipeline resources to the Databricks workspace.

---

## 📂 Project Structure

```text
OpenSky-Flight-Pipeline/
│
├── dab/
│   ├── databricks.yml
│   ├── resources/
│   │   └── blog_opensky.pipeline.yml
│   │
│   └── src/
│       └── opensky-pipeline/
│           └── transformations/
│               ├── ingest_flights.py
│               └── flights_stats.sql
│
├── misc/
│   └── Project images and GIFs
│
├── src/
│   └── not_used/
│       └── Reference source files
│
├── Lakeflow-Pipelines-StepByStep-Instructions.md
├── README.md
├── LICENSE
└── NOTICE
```

---

## ▶️ How to Run the Project

### Prerequisites

- Databricks workspace.
- Databricks CLI installed and authenticated.
- Python and Git.
- OpenSky API credentials.
- Access to the required Databricks pipeline features.

### Step 1: Clone the repository

```bash
git clone https://github.com/ohdudeee/OpenSky-Flight-Pipeline.git
cd OpenSky-Flight-Pipeline
```

### Step 2: Configure Databricks authentication

Configure your Databricks CLI profile using your own workspace URL and authentication method.

### Step 3: Configure secrets

Create a Databricks secret scope named `opensky-api` and add:

- `client_id`
- `client_secret`

Do not place actual credentials in source code or GitHub.

### Step 4: Validate the bundle

```bash
cd dab

databricks bundle validate --profile YOUR_PROFILE
```

### Step 5: Deploy the pipeline

```bash
databricks bundle deploy --profile YOUR_PROFILE
```

### Step 6: Run the pipeline

Open your Databricks workspace, locate the deployed pipeline, and start a pipeline update.

---

## 📊 Project Results

- Successfully deployed the OpenSky streaming pipeline on Databricks Free Edition.
- Ingested approximately 2,600+ aircraft records during a successful run.
- Created the `ingest_flights` streaming table.
- Created the `flight_stats` materialized view.
- Implemented two data quality expectations.
- Verified that both expectations were met in a successful pipeline run.

*Record counts are from a development run and may vary between executions.*

---

## 🎯 Key Learning Outcomes

- Building streaming data pipelines with PySpark.
- Working with custom Spark data sources.
- Implementing Spark Declarative Pipelines.
- Applying data quality expectations.
- Creating SQL materialized views.
- Managing API credentials securely.
- Deploying Databricks resources using Asset Bundles.
- Managing projects using Git and GitHub.

---

## 📚 References & Acknowledgements

This project is based on and adapted from the Databricks OpenSky Network example and its accompanying tutorial.

- [Databricks OpenSky Network Repository](https://github.com/databricks/tmm/tree/main/Lakeflow-OpenSkyNetwork)
- [Databricks Blog: Processing Millions of Events from Thousands of Aircraft with One Declarative Pipeline](https://www.databricks.com/blog/processing-millions-events-thousands-aircraft-one-declarative-pipeline)
- [OpenSky Network](https://opensky-network.org/)
- [Apache Spark Documentation](https://spark.apache.org/docs/latest/)

Original licensing and attribution information is retained in the repository's `LICENSE` and `NOTICE` files.

---

**Developed as a Data Engineering learning project using Apache Spark and Databricks.**
