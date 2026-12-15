# Text-to-SQL AI Assistant

An AI-powered application that converts natural language questions into SQL queries and retrieves results from a company database using a Large Language Model (LLM).

## Project Overview

The Text-to-SQL AI Assistant allows users to interact with structured database information using plain English instead of writing SQL queries manually.

The application uses Ollama with the Qwen 2.5 3B model to generate SQL queries, validates generated queries, executes safe queries against a SQLite database, and displays results through a Streamlit interface.

## Features

- Natural language to SQL generation.
- Local LLM integration using Ollama.
- SQLite database integration.
- SQL query validation.
- Interactive Streamlit dashboard.
- Database overview with employee, department, project, and salary metrics.
- Database schema viewer.
- Sample questions for users.
- Query history during the current session.
- Download query results as CSV.
- Clear query history.

## Technology Stack

- **Programming Language:** Python
- **LLM:** Ollama – Qwen 2.5 3B
- **Frontend:** Streamlit
- **Database:** SQLite
- **Libraries:** Pandas, SQLAlchemy, Ollama

## Project Structure

Text-to-SQL-AI-Assistant/
│
├── app.py
│
├── database/
│   ├── create_database.py
│   ├── insert_data.py
│   ├── view_data.py
│   ├── sql_practice.py
│   └── company.db
│
├── src/
│   ├── llm_connection.py
│   ├── sql_generator.py
│   ├── query_executor.py
│   ├── sql_validator.py
│   ├── dashboard.py
│   └── text_to_sql.py
│
├── assets/
├── requirements.txt
├── README.md
└── .gitignore

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YazhiniV16/Text-to-SQL-AI-Assistant.git
cd Text-to-SQL-AI-Assistant
```

### 2. Create a virtual environment

```bash
py -3.12 -m venv venv
```

### 3. Activate the virtual environment

Windows:

```bash
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```


### 6. Install and Start Ollama

Download Ollama from:

https://ollama.com/

Pull the required model:

```bash
ollama pull qwen2.5:3b

### 6. Run the application

```bash
streamlit run app.py
```

## Example Questions

- Show all employees.
- Show employees working in the Data Engineering department.
- Find employees whose age is greater than 28.
- Show the total number of employees in each department.
- Find employees earning more than 50000.
- Show all ongoing projects.

## Application Workflow

1. User enters a question in natural language.
2. Ollama generates an SQL query.
3. SQL validation checks the generated query.
4. SQLite executes the query.
5. Streamlit displays the results.

## Application Screenshot

![Text-to-SQL AI Assistant](assets/text_to_sql_screenshot.png)

## Future Enhancements

- Implement advanced SQL validation using a SQL parser.
- Extend database compatibility to PostgreSQL and MySQL.
- Add interactive visualizations for query results.
- Improve error handling and SQL query explanations.
- Support conversational follow-up questions.
- Introduce role-based access control for database operations.

## Key Technical Highlights

- Developed a modular Text-to-SQL application using Python.
- Integrated Ollama with Qwen 2.5 3B for local LLM-based SQL generation.
- Implemented SQL query validation before database execution.
- Integrated SQLite for relational data storage and retrieval.
- Built reusable Python modules for SQL generation and query execution.
- Developed an interactive Streamlit dashboard for query results.
- Implemented session-based query history and CSV export functionality.
