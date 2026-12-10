
import sqlite3
import pandas as pd

# Database path
DATABASE_PATH = "database/company.db"


# Function to execute SQL query
def execute_sql(query):

    connection = sqlite3.connect(DATABASE_PATH)

    try:
        # Enable query execution through a read-only connection
        connection.close()

        connection = sqlite3.connect(
            f"file:{DATABASE_PATH}?mode=ro",
            uri=True
        )

        # Execute SQL and convert results into DataFrame
        df = pd.read_sql_query(query, connection)

        return df

    finally:
        connection.close()


# Test query
sql_query = """
SELECT e.employee_name
FROM employees e
JOIN departments d
ON e.department_id = d.department_id
WHERE d.department_name = 'Data Engineering'
"""

# Execute query
result = execute_sql(sql_query)

print("\nQUERY RESULTS:")
print(result.to_string(index=False))
