
from sql_generator import generate_sql
from query_executor import execute_sql
from sql_validator import validate_sql


# Ask the user for a question
user_question = input("\nAsk a question about the company database: ")


# Generate SQL using AI
generated_sql = generate_sql(user_question)

print("\nGENERATED SQL:")
print(generated_sql)


# Validate generated SQL
if validate_sql(generated_sql):

    print("\nSQL validation successful!")

    # Execute the SQL query
    result = execute_sql(generated_sql)

    print("\nQUERY RESULTS:")

    if result.empty:
        print("No records found.")
    else:
        print(result.to_string(index=False))

else:
    print("\nUnsafe SQL query detected!")
    print("Query execution blocked.")
