from datetime import datetime

import pytest
from pyspark.sql import SparkSession

from pipeline.cleaning import clean_trips


@pytest.fixture(scope="session")
def spark():
    return SparkSession.builder.master("local[1]").appName("test").getOrCreate()


def test_clean_trips_removes_bad_rows(spark):
    rows = [
        (datetime(2025, 1, 1, 10, 0), datetime(2025, 1, 1, 10, 30), 10.0, 3.0),  # good
        (datetime(2025, 1, 1, 10, 0), datetime(2025, 1, 1, 10, 30), -5.0, 3.0),  # bad fare
        (datetime(2025, 1, 1, 10, 0), datetime(2025, 1, 1, 10, 30), 10.0, 0.0),  # zero distance
        (datetime(2025, 1, 1, 11, 0), datetime(2025, 1, 1, 10, 0), 10.0, 3.0),   # dropoff before pickup
    ]
    cols = ["tpep_pickup_datetime", "tpep_dropoff_datetime", "fare_amount", "trip_distance"]
    df = spark.createDataFrame(rows, cols)

    result = clean_trips(df)

    assert result.count() == 1
