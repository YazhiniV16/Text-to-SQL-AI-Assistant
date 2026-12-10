
import sqlite3

# Step 1: Connect to SQLite database
connection = sqlite3.connect("database/company.db")

# Step 2: Create cursor
cursor = connection.cursor()

# Step 3: Create Departments table
cursor.execute("""
CREATE TABLE IF NOT EXISTS departments (
    department_id INTEGER PRIMARY KEY,
    department_name TEXT NOT NULL,
    location TEXT
)
""")

# Step 4: Create Employees table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    employee_id INTEGER PRIMARY KEY,
    employee_name TEXT NOT NULL,
    age INTEGER,
    department_id INTEGER,
    job_title TEXT,
    FOREIGN KEY (department_id)
    REFERENCES departments(department_id)
)
""")

# Step 5: Create Salaries table
cursor.execute("""
CREATE TABLE IF NOT EXISTS salaries (
    salary_id INTEGER PRIMARY KEY,
    employee_id INTEGER,
    salary REAL,
    bonus REAL,
    FOREIGN KEY (employee_id)
    REFERENCES employees(employee_id)
)
""")

# Step 6: Create Projects table
cursor.execute("""
CREATE TABLE IF NOT EXISTS projects (
    project_id INTEGER PRIMARY KEY,
    project_name TEXT NOT NULL,
    employee_id INTEGER,
    project_status TEXT,
    FOREIGN KEY (employee_id)
    REFERENCES employees(employee_id)
)
""")

# Step 7: Save database changes
connection.commit()

# Step 8: Close database connection
connection.close()

print("Company database and tables created successfully!")
