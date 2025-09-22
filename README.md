# 🚀 Sales Data ELT Pipeline – dlt + Snowflake

This project demonstrates a **real-world ELT pipeline** that ingests CSV data (customers, orders, payments) and loads it into **Snowflake** using the dlt Python library.

## 📋 Project Overview

- **Extract**: Read CSV files (customers, orders, payments)
- **Load**: Push data into Snowflake using `dlt.pipeline()`
- **Transform**: (Optional) Apply transformations in Snowflake or with Python

This setup mirrors a typical **corporate pipeline** for handling sales data at scale.

## 🗂️ Project Structure

```
dlt_project/
├── data/
│   ├── customers.csv
│   ├── orders.csv
│   └── payments.csv
├── src/
│   └── elt.py
├── .dlt/
│   ├── secrets.toml
│   └── config.toml
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Prerequisites

- Python 3.9+
- A Snowflake account with a warehouse, database, and schema created
- Required Python packages (see Installation section)

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/bellonbits/Sales_Data_ELT_Pipeline-_dlt-_Snowflake
   cd dlt_project
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   
   Or install manually:
   ```bash
   pip install dlt pandas snowflake-connector-python
   ```

3. **Set up environment**
   ```bash
   dlt init
   ```

## 🔑 Configure Snowflake Credentials

Create a `.dlt/secrets.toml` file in your project root (**never commit this file**):

```toml
[destination.snowflake.credentials]
host = "your-account-name"           # Only the account name, no .snowflakecomputing.com
username = "YOUR_USERNAME"
password = "YOUR_PASSWORD"
role = "YOUR_ROLE"                   # e.g., "ACCOUNTADMIN"
warehouse = "YOUR_WAREHOUSE"
database = "YOUR_DATABASE"
schema = "YOUR_SCHEMA"
```

### Environment Variables (Alternative)

You can also use environment variables:

```bash
export SNOWFLAKE_HOST="your-account-name"
export SNOWFLAKE_USERNAME="your-username"
export SNOWFLAKE_PASSWORD="your-password"
export SNOWFLAKE_ROLE="your-role"
export SNOWFLAKE_WAREHOUSE="your-warehouse"
export SNOWFLAKE_DATABASE="your-database"
export SNOWFLAKE_SCHEMA="your-schema"
```

## 📝 ELT Script (`src/elt.py`)

```python
import dlt
import pandas as pd
import os
from pathlib import Path

def load_csv_data():
    """Load CSV files into DataFrames"""
    data_dir = Path("data")
    
    customers_df = pd.read_csv(data_dir / "customers.csv")
    orders_df = pd.read_csv(data_dir / "orders.csv")
    payments_df = pd.read_csv(data_dir / "payments.csv")
    
    return customers_df, orders_df, payments_df

def run_pipeline():
    """Execute the ELT pipeline"""
    # Load data
    customers_df, orders_df, payments_df = load_csv_data()
    
    # Create pipeline
    pipeline = dlt.pipeline(
        pipeline_name="sales_pipeline",
        destination="snowflake",
        dataset_name="raw"  # This will be your Snowflake schema
    )
    
    # Load each DataFrame to Snowflake
    print("Loading customers data...")
    pipeline.run(customers_df.to_dict(orient="records"), table_name='customers')
    
    print("Loading orders data...")
    pipeline.run(orders_df.to_dict(orient="records"), table_name='orders')
    
    print("Loading payments data...")
    pipeline.run(payments_df.to_dict(orient="records"), table_name='payments')
    
    print("✅ Data successfully loaded into Snowflake!")

if __name__ == "__main__":
    run_pipeline()
```

## ▶️ Running the Pipeline

1. **Ensure your CSV files are in the `data/` directory**

2. **Run the ELT script**
   ```bash
   python src/elt.py
   ```

3. **Monitor the output** for any errors or success messages

## 🔍 Verifying Data in Snowflake

After running the script, log into Snowflake and verify your data:

```sql
-- Switch to your database and schema
USE DATABASE YOUR_DATABASE;
USE SCHEMA YOUR_SCHEMA;

-- Check if tables were created
SHOW TABLES;

-- Verify data was loaded
SELECT * FROM CUSTOMERS LIMIT 10;
SELECT * FROM ORDERS LIMIT 10;
SELECT * FROM PAYMENTS LIMIT 10;

-- Check record counts
SELECT COUNT(*) as customer_count FROM CUSTOMERS;
SELECT COUNT(*) as order_count FROM ORDERS;
SELECT COUNT(*) as payment_count FROM PAYMENTS;
```

## 📊 Sample Data Format

### customers.csv
```csv
customer_id,first_name,last_name,email,registration_date
1,John,Doe,john.doe@email.com,2023-01-15
2,Jane,Smith,jane.smith@email.com,2023-02-20
```

### orders.csv
```csv
order_id,customer_id,order_date,status,total_amount
1001,1,2023-03-10,completed,150.00
1002,2,2023-03-12,pending,89.99
```

### payments.csv
```csv
payment_id,order_id,payment_method,amount,payment_date
2001,1001,credit_card,150.00,2023-03-10
2002,1002,paypal,89.99,2023-03-12
```

## 🔧 Configuration Options

### `config.toml` (Optional)

```toml
[pipeline.sales_pipeline]
full_refresh = false  # Set to true to recreate tables on each run

[sources.csv]
chunk_size = 1000    # Process CSV files in chunks
```

## 📝 Best Practices & Notes

- **Security**: Never commit `.dlt/secrets.toml` or any files containing credentials
- **Schema Evolution**: dlt automatically handles schema changes in your CSV files
- **Incremental Loads**: Configure dlt for incremental loading to process only new data
- **Error Handling**: Add try-catch blocks for production use
- **Logging**: Implement proper logging for monitoring pipeline runs
- **Data Validation**: Consider adding data quality checks before loading

## 🚀 Advanced Features

### Incremental Loading
```python
# Add to your pipeline configuration
@dlt.resource(primary_key="customer_id")
def customers():
    return customers_df.to_dict(orient="records")
```

### Custom Schema
```python
# Define custom column types
from dlt.common.schema import Schema

schema = Schema("sales_schema")
# Add custom definitions as needed
```

## 🐛 Troubleshooting

### Common Issues

1. **Connection Error**: Verify your Snowflake credentials and network connectivity
2. **Permission Error**: Ensure your Snowflake user has the necessary privileges
3. **Schema Mismatch**: Check that your CSV headers match expected column names
4. **Large Files**: For large CSV files, consider using chunking or streaming

### Debug Mode
```bash
# Run with debug logging
DLT_LOG_LEVEL=DEBUG python src/elt.py
```

## 📚 References

- [dlt Documentation](https://dlthub.com/docs)
- [Snowflake Documentation](https://docs.snowflake.com/)
- [dlt Snowflake Destination](https://dlthub.com/docs/destinations/snowflake)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

**Built with ❤️ using dlt and Snowflake**
