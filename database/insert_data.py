
import sqlite3

# Step 1: Connect to the existing database
connection = sqlite3.connect("database/company.db")

# Step 2: Create cursor
cursor = connection.cursor()

# Step 3: Insert Departments
departments = [
    (1, "IT", "Bangalore"),
    (2, "HR", "Chennai"),
    (3, "Finance", "Mumbai"),
    (4, "Data Engineering", "Bangalore"),
    (5, "Marketing", "Hyderabad")
]

cursor.executemany("""
INSERT OR IGNORE INTO departments
(department_id, department_name, location)
VALUES (?, ?, ?)
""", departments)


# Step 4: Insert Employees
employees = [
    (101, "Arun", 28, 1, "Software Engineer"),
    (102, "Priya", 26, 4, "Data Engineer"),
    (103, "Rahul", 30, 3, "Financial Analyst"),
    (104, "Divya", 27, 2, "HR Executive"),
    (105, "Karthik", 32, 4, "Senior Data Engineer"),
    (106, "Sneha", 25, 5, "Marketing Analyst"),
    (107, "Vikram", 29, 1, "Python Developer"),
    (108, "Meena", 31, 4, "Data Scientist")
]

cursor.executemany("""
INSERT OR IGNORE INTO employees
(employee_id, employee_name, age, department_id, job_title)
VALUES (?, ?, ?, ?, ?)
""", employees)


# Step 5: Insert Salaries
salaries = [
    (1, 101, 60000, 5000),
    (2, 102, 75000, 8000),
    (3, 103, 65000, 6000),
    (4, 104, 45000, 3000),
    (5, 105, 95000, 12000),
    (6, 106, 50000, 4000),
    (7, 107, 70000, 7000),
    (8, 108, 85000, 10000)
]

cursor.executemany("""
INSERT OR IGNORE INTO salaries
(salary_id, employee_id, salary, bonus)
VALUES (?, ?, ?, ?)
""", salaries)


# Step 6: Insert Projects
projects = [
    (1, "Cloud Migration", 101, "Completed"),
    (2, "Data Pipeline Development", 102, "In Progress"),
    (3, "Financial Reporting", 103, "Completed"),
    (4, "Employee Management System", 104, "In Progress"),
    (5, "ETL Automation", 105, "In Progress"),
    (6, "Marketing Analytics", 106, "Completed"),
    (7, "API Development", 107, "In Progress"),
    (8, "Customer Data Platform", 108, "Completed")
]

cursor.executemany("""
INSERT OR IGNORE INTO projects
(project_id, project_name, employee_id, project_status)
VALUES (?, ?, ?, ?)
""", projects)


# Step 7: Save all changes
connection.commit()

# Step 8: Close connection
connection.close()

print("Company sample data inserted successfully!")
