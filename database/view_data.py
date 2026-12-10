
import sqlite3

import pandas as pd

# Connect to the database
connection = sqlite3.connect("database/company.db")

# List of database tables
tables = [
    "departments",
    "employees",
    "salaries",
    "projects"
]

# Display records from each table
for table in tables:

    print("\n================================")
    print(f"TABLE: {table.upper()}")
    print("================================")

    query = f"SELECT * FROM {table}"

    # Read SQL data into a Pandas DataFrame
    df = pd.read_sql_query(query, connection)

    # Display the records
    print(df.to_string(index=False))

    # Display total records
    print(f"\nTotal Records: {len(df)}")

# Close connection
connection.close()
