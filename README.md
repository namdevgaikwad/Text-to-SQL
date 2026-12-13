# Text-to-SQL: Natural Language Database Querying with Local LLM

Convert natural language questions into SQL queries using a locally running Large Language Model (LLM).

This project uses **Ollama and Qwen3:4B** to understand user questions, generate SQLite queries, and retrieve database results through an interactive Streamlit interface.

The application allows users to interact with relational databases without manually writing SQL queries.

## 🚀 Features

- **Natural Language to SQL:** Convert everyday English questions into SQL queries.
- **Local LLM Integration:** Uses Qwen3:4B through Ollama without requiring an external LLM API.
- **Schema-Aware Generation:** Retrieves database schema information to help generate relevant SQL queries.
- **SQL Execution:** Executes generated queries against an SQLite database.
- **Read-Only Query Protection:** Uses SQLite authorization to restrict database write operations.
- **Interactive Chat Interface:** Streamlit-based interface for submitting questions and viewing results.
- **Query Visualization:** Displays generated SQL queries and database results in tabular format.
- **Chat History:** Maintains conversation messages during the application session.

## 🛠️ Technology Stack

| Technology            | Purpose                                           |
| --------------------- | ------------------------------------------------- |
| Python                | Core programming language                         |
| Ollama                | Local LLM runtime                                 |
| Qwen3:4B              | Natural language understanding and SQL generation |
| SQLite                | Relational database                               |
| Streamlit             | Interactive web interface                         |
| Ollama Python Library | Python-to-Ollama communication                    |

## 🏗️ Project Architecture

```text
             User
              |
              v
       Streamlit Interface
              |
              v
       Natural Language Input
              |
              v
        Python Backend
              |
              v
       Database Schema
              |
              v
         Ollama API
              |
              v
          Qwen3:4B
              |
              v
        SQL Generation
              |
              v
        SQL Authorization
              |
              v
        SQLite Database
              |
              v
        Query Results
              |
              v
       Streamlit Interface
```

## 📁 Project Structure

```text
Text-to-SQL/
│
├── database/
│   └── company.db
│
├── app.py
├── create_db.py
├── text_to_sql.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 💻 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/namdevgaikwad/Text-to-SQL.git

cd Text-to-SQL
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Download and install Ollama:

[https://ollama.com/download](https://ollama.com/download)

### 5. Download the LLM

Pull the Qwen3:4B model:

```bash
ollama pull qwen3:4b
```

Verify the installed model:

```bash
ollama list
```

### 6. Create the Database

```bash
python create_db.py
```

This creates an SQLite database containing three relational tables:

- Customers
- Products
- Orders

The database is populated with sample records for testing.

### 7. Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the local application in your browser:

```text
http://localhost:8501
```

## 📊 Database Schema

The project uses three interconnected tables.

| Table     | Description                           |
| --------- | ------------------------------------- |
| customers | Stores customer information           |
| products  | Stores product information            |
| orders    | Stores customer purchase transactions |

### Relationships

- Customers → Orders: One-to-Many
- Products → Orders: One-to-Many

## 💬 Example Queries

Users can ask questions in natural language.

| Natural Language Question                    | SQL Operation            |
| -------------------------------------------- | ------------------------ |
| Show all customers.                          | SELECT                   |
| Find customers from Pune.                    | WHERE                    |
| Show products costing more than 10000.       | Filtering                |
| Calculate total revenue from orders.         | SUM                      |
| Show customer names and their order amounts. | JOIN                     |
| Find the customer who spent the most money.  | JOIN, GROUP BY, ORDER BY |

## 🔒 Security

The application implements SQLite's database authorization mechanism to restrict write operations.

The current implementation allows read-oriented SQL operations and restricts database modifications through the SQLite authorizer.

**Note:** This is a foundational security implementation. Production deployments would require additional SQL validation, resource limits and stronger execution controls.

## 🔮 Future Improvements

- Self-correcting SQL generation using LLM feedback.
- Conversation memory for contextual follow-up questions.
- Improved SQL validation and security.
- Support for additional database systems.
- Query performance evaluation.
- Enhanced user interface and result visualization.

## 👨‍💻 Author

**Namdev Gaikwad**

AI/ML Engineering Student | Exploring Generative AI, LLMs and AI Applications.

GitHub: [https://github.com/namdevgaikwad](https://github.com/namdevgaikwad)

---

⭐ If you find this project interesting, consider giving the repository a star!
