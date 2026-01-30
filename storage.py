import os
import pyarrow as pa
import pyarrow.parquet as pq

def save_parquet(df, path="data/tweets.parquet"):
    os.makedirs("data", exist_ok=True)
    table = pa.Table.from_pandas(df)
    pq.write_table(table, path)
