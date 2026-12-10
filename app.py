import streamlit as st

from src.sql_generator import generate_sql
from src.query_executor import execute_sql
from src.sql_validator import validate_sql
from src.dashboard import get_dashboard_metrics, get_database_schema


# Page configuration
st.set_page_config(
    page_title="Text-to-SQL AI Assistant",
    page_icon="🤖",
    layout="wide"
)
# =====================================
# QUERY HISTORY
# =====================================

if "query_history" not in st.session_state:
    st.session_state.query_history = []

# Application title
st.title("🤖 Text-to-SQL AI Assistant")

st.write(
    "Ask questions about company data in plain English. "
    "AI will generate SQL and retrieve the results."
)

# =====================================
# DATABASE OVERVIEW
# =====================================

st.subheader("Company Database Overview")

metrics = get_dashboard_metrics()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Employees", metrics["employees"])

with col2:
    st.metric("Total Departments", metrics["departments"])

with col3:
    st.metric("Total Projects", metrics["projects"])

with col4:
    st.metric(
        "Average Salary",
        f"{metrics['average_salary']:,.2f}"
    )

st.divider()


# =====================================
# DATABASE SCHEMA VIEWER
# =====================================

st.subheader("Database Schema")

with st.expander("View Available Tables and Columns"):

    schema = get_database_schema()

    for table_name, columns in schema.items():

        st.markdown(f"### Table: `{table_name}`")

        for column in columns:

            primary_key = (
                " (Primary Key)"
                if column["primary_key"]
                else ""
            )

            st.write(
                f"- **{column['column']}** "
                f"({column['type']}){primary_key}"
            )


# =====================================
# SAMPLE QUESTIONS
# =====================================

st.subheader("Try These Sample Questions")

sample_questions = [
    "Show all employees",
    "Show employees working in the Data Engineering department",
    "Find employees whose age is greater than 28",
    "Show the total number of employees in each department",
    "Find employees earning more than 50000",
    "Show all ongoing projects"
]

selected_question = st.selectbox(
    "Choose a sample question:",
    ["Select a question"] + sample_questions
)

# User question
user_question = st.text_area(
    "Enter your question:",
    value="" if selected_question == "Select a question" else selected_question,
    placeholder="Type your own question here..."
)


# Generate SQL button
if st.button("Generate SQL"):

    if not user_question.strip():

        st.warning("Please enter a question.")

    else:

        with st.spinner("Generating SQL using AI..."):

            try:

                generated_sql = generate_sql(user_question)

                st.subheader("Generated SQL")

                st.code(generated_sql, language="sql")

                if validate_sql(generated_sql):

                    result = execute_sql(generated_sql)

                    # Save query history
                    st.session_state.query_history.append({
                        "question": user_question,
                        "sql": generated_sql
                    })

                    st.subheader("Query Results")

                    # Display query results
                    st.dataframe(result, use_container_width=True)

                    # Convert results into CSV format
                    csv_data = result.to_csv(index=False).encode("utf-8")

                    # Download button
                    st.download_button(
                        label="Download Results as CSV",
                        data=csv_data,
                        file_name="query_results.csv",
                        mime="text/csv"
                    )

                else:

                    st.error("Unsafe SQL query detected. Execution blocked.")

            except Exception as error:

                st.error(f"Something went wrong: {error}")

            # =====================================
# QUERY HISTORY DISPLAY
# =====================================

st.divider()

st.subheader("Query History")
if st.button("Clear Query History"):

    st.session_state.query_history = []

    st.success("Query history cleared successfully!")

if st.session_state.query_history:

    for index, item in enumerate(
        reversed(st.session_state.query_history),
        start=1
    ):

        with st.expander(f"Query {index}: {item['question']}"):

            st.code(item["sql"], language="sql")

else:
    st.info("No query history available yet.")