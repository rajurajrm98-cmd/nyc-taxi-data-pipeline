from pyspark.sql import DataFrame
from pyspark.sql import functions as F


def clean_trips(df: DataFrame) -> DataFrame:
    """Silver layer cleaning rules for NYC taxi trips."""
    return (
        df.dropDuplicates()
        .dropna(subset=["tpep_pickup_datetime", "tpep_dropoff_datetime", "fare_amount"])
        .filter(F.col("fare_amount") > 0)
        .filter(F.col("trip_distance") > 0)
        .filter(F.col("tpep_dropoff_datetime") > F.col("tpep_pickup_datetime"))
    )
