from pyspark.sql import DataFrame
from pyspark.sql.functions import current_timestamp
def clean_column_names(df):
    return df.toDF(*[c.strip().lower().replace(" ", "_") for c in df.columns])


def add_ingestion_time(df):
    from pyspark.sql.functions import current_timestamp
    return df.withColumn("ingestion_time", current_timestamp())
