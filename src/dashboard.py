
import sqlite3
import pandas as pd

DATABASE_PATH = "database/company.db"


def get_dashboard_metrics():

    connection = sqlite3.connect(DATABASE_PATH)

    try:
        total_employees = pd.read_sql_query(
            "SELECT COUNT(*) AS total FROM employees",
            connection
        ).iloc[0]["total"]

        total_departments = pd.read_sql_query(
            "SELECT COUNT(*) AS total FROM departments",
            connection
        ).iloc[0]["total"]

        total_projects = pd.read_sql_query(
            "SELECT COUNT(*) AS total FROM projects",
            connection
        ).iloc[0]["total"]

        average_salary = pd.read_sql_query(
            "SELECT AVG(salary) AS average FROM salaries",
            connection
        ).iloc[0]["average"]

        return {
            "employees": int(total_employees),
            "departments": int(total_departments),
            "projects": int(total_projects),
            "average_salary": float(average_salary or 0)
        }

    finally:
        connection.close()


def get_database_schema():

    connection = sqlite3.connect(DATABASE_PATH)

    try:
        cursor = connection.cursor()

        # Get all table names
        cursor.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            AND name NOT LIKE 'sqlite_%'
        """)

        tables = cursor.fetchall()

        schema = {}

        # Get columns for each table
        for table in tables:

            table_name = table[0]

            cursor.execute(
                f"PRAGMA table_info('{table_name}')"
            )

            columns = cursor.fetchall()

            schema[table_name] = [
                {
                    "column": column[1],
                    "type": column[2],
                    "primary_key": bool(column[5])
                }
                for column in columns
            ]

        return schema

    finally:
        connection.close()
