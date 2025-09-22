import dlt
import pandas as pd

# Step 1: Load CSVs into DataFrames
customers_df = pd.read_csv("customers.csv")
orders_df = pd.read_csv("orders.csv")
payments_df = pd.read_csv("payments.csv")

#create pipeline
pipeline = dlt.pipeline(
    pipeline_name="sales_pipeline",
    destination="snowflake",
    dataset_name="raw"
)

# Step 3: Load each DataFrame into Snowflake
pipeline.run(customers_df.to_dict(orient="records"), table_name='customers')
pipeline.run(orders_df.to_dict(orient="records"), table_name='orders')
pipeline.run(payments_df.to_dict(orient="records"), table_name='payments')

print("Data loaded into Snowflake!")