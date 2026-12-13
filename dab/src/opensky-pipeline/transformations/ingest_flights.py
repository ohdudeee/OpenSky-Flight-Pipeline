
# Use PySpark Declarative Pipelines
from pyspark import pipelines as dp

# Import and register the OpenSky data source
from pyspark_datasources import OpenSkyDataSource
spark.dataSource.register(OpenSkyDataSource)

REGION = "EUROPE"
INTERVAL = 5

# Retrieve credentials securely from Databricks secrets
CLIENT_ID = dbutils.secrets.get(
    scope="opensky-api",
    key="client_id"
)

CLIENT_SECRET = dbutils.secrets.get(
    scope="opensky-api",
    key="client_secret"
)


@dp.table
@dp.expect_or_drop("valid_aircraft_id", "icao24 IS NOT NULL")
@dp.expect_or_drop("valid_ingestion_time", "time_ingest IS NOT NULL")
def ingest_flights():
    return (
        spark.readStream
        .format("opensky")
        .option("region", REGION)
        .option("interval", INTERVAL)
        .option("client_id", CLIENT_ID)
        .option("client_secret", CLIENT_SECRET)
        .load()
    )
