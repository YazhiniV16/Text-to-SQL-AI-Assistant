
import sqlite3
import pandas as pd

# Connect to company database
connection = sqlite3.connect("database/company.db")

# First SQL query
query = """
SELECT *
FROM employees
WHERE department_id = 4
"""

# Execute query and display results
df = pd.read_sql_query(query, connection)

print("ALL EMPLOYEES")
print(df.to_string(index=False))

connection.close()
