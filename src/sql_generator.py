
import ollama

# Select AI model
MODEL_NAME = "qwen2.5:3b"

# Database schema information
DATABASE_SCHEMA = """
Table: employees
Columns:
- employee_id
- employee_name
- age
- department_id
- job_title

Table: departments
Columns:
- department_id
- department_name
- location

Table: salaries
Columns:
- salary_id
- employee_id
- salary
- bonus

Table: projects
Columns:
- project_id
- project_name
- employee_id
- project_status
"""

# Function to generate SQL
def generate_sql(user_question):

    prompt = f"""
You are an expert SQL query generator.

Your task is to convert natural language questions
into SQLite SQL queries.

Here is the database schema:

{DATABASE_SCHEMA}

Rules:
1. Generate only SELECT queries.
2. Use only the tables and columns provided.
3. Use JOIN when multiple tables are required.
4. Return only the SQL query.
5. Do not include Markdown formatting.
6. Never generate INSERT, UPDATE, DELETE or DROP.

User question:
{user_question}

SQL Query:
"""

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"].strip()


# Test the SQL generator
question = "Show all employees working in the Data Engineering department"

sql_query = generate_sql(question)

print("\nUSER QUESTION:")
print(question)

print("\nGENERATED SQL:")
print(sql_query)
