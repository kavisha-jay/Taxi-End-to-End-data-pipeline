import pandas as pd

df = pd.read_parquet("data/raw/yellow_tripdata_2023-01.parquet")

print(df.head())
print(df.columns)
print(df.shape)