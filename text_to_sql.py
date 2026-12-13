import sqlite3
import ollama
import re
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent

# Database path
DB_PATH = BASE_DIR / "database" / "company.db"

# Ollama configuration
MODEL = "qwen3:4b"


# ----------------------------------
# 1. Get Database Schema
# ----------------------------------

def get_database_schema():

    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
    """)

    tables = cursor.fetchall()

    schema = ""

    for table in tables:

        table_name = table[0]

        cursor.execute(f'PRAGMA table_info("{table_name}")')

        columns = cursor.fetchall()

        schema += f"\nTable: {table_name}\n"

        for column in columns:
            schema += f"- {column[1]} ({column[2]})\n"

    conn.close()

    return schema


# ----------------------------------
# 2. Generate SQL using Ollama
# ----------------------------------

def generate_sql(question, schema):

    prompt = f"""
    You are an expert SQLite SQL developer.

    Your task is to convert natural language questions
    into valid SQLite SQL queries.

    DATABASE SCHEMA:

    {schema}

    RULES:

    1. Generate only valid SQLite SQL.
    2. Use only tables and columns present in the schema.
    3. Generate only SELECT queries.
    4. Never generate INSERT, UPDATE, DELETE or DROP.
    5. Do not invent table or column names.
    6. Return only the SQL query.
    7. Do not include explanations or markdown.

    USER QUESTION:

    {question}

    /no_think
    """

    response = ollama.chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    sql = response.message.content.strip()

    # Remove thinking tags if present
    sql = re.sub(
        r"<think>.*?</think>",
        "",
        sql,
        flags=re.DOTALL
    ).strip()

    # Extract SQL from markdown code blocks
    match = re.search(
        r"```(?:sql)?\s*(.*?)```",
        sql,
        re.IGNORECASE | re.DOTALL
    )

    if match:
        sql = match.group(1).strip()

    return sql


# ----------------------------------
# 3. Execute SQL Safely
# ----------------------------------

def execute_sql(query):

    conn = sqlite3.connect(str(DB_PATH))

    # Allow only read operations
    def authorize(action, arg1, arg2, database, trigger):

        allowed_actions = {
            sqlite3.SQLITE_SELECT,
            sqlite3.SQLITE_READ,
            sqlite3.SQLITE_FUNCTION,
            sqlite3.SQLITE_RECURSIVE
        }

        if action in allowed_actions:
            return sqlite3.SQLITE_OK

        return sqlite3.SQLITE_DENY

    conn.set_authorizer(authorize)

    try:

        cursor = conn.cursor()

        cursor.execute(query)

        results = cursor.fetchall()

        columns = [
            description[0]
            for description in cursor.description
        ]

        return columns, results

    finally:
        conn.close()


# ----------------------------------
# 4. Main Application
# ----------------------------------

def main():

    print("\n================================")
    print("       TEXT TO SQL SYSTEM")
    print("================================")

    question = input("\nAsk your database: ")

    print("\nFetching database schema...")

    schema = get_database_schema()

    print("\nGenerating SQL using Qwen3:4B...")

    sql_query = generate_sql(question, schema)

    print("\nGenerated SQL:")
    print(sql_query)

    print("\nExecuting SQL query...")

    try:

        columns, results = execute_sql(sql_query)

        print("\nQuery Results:")

        print(columns)

        for row in results:
            print(row)

        print(f"\nTotal rows: {len(results)}")

    except sqlite3.Error as error:

        print("\nSQL Execution Error:", error)


if __name__ == "__main__":
    main()