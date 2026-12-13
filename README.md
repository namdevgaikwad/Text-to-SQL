\# Text-to-SQL: Natural Language to SQL Query Generator



A Python-based project exploring how Large Language Models (LLMs) can bridge the gap between natural language and SQL databases.



\## Project Overview



The objective of this project is to develop a system that allows users to interact with structured databases using natural language instead of manually writing SQL queries.



The current implementation establishes an OpenAI API connection and creates a sample SQLite database containing customer, product, and order information.



\*\*Project Status:\*\* Initial development / Prototype.



\## Current Features



\- SQLite database creation using Python.

\- Three relational database tables: Customers, Products, and Orders.

\- Sample data insertion.

\- OpenAI API integration.

\- Environment variable management using Python dotenv.



\## Technology Stack



| Technology        | Purpose                         |

| ----------------- | ------------------------------- |

| Python            | Core programming language       |

| SQLite            | Relational database             |

| OpenAI API        | LLM integration                 |

| OpenAI Python SDK | API communication               |

| python-dotenv     | Environment variable management |

| Git \& GitHub      | Version control                 |



\## Project Structure



```text

Text-to-SQL/

│

├── database/

│

├── create\_db.py

├── text\_to\_sql.py

├── requirements.txt

├── .env

├── .gitignore

└── README.md

```



\## Database Schema



The sample database contains three tables:



\*\*Customers\*\*



\- customer\_id

\- customer\_name

\- city

\- email



\*\*Products\*\*



\- product\_id

\- product\_name

\- category

\- price



\*\*Orders\*\*



\- order\_id

\- customer\_id

\- product\_id

\- quantity

\- amount

\- order\_date



\## Planned Improvements



\- \[ ] Implement natural language to SQL generation.

\- \[ ] Provide database schema context to the LLM.

\- \[ ] Execute generated SQL queries.

\- \[ ] Add SQL query validation.

\- \[ ] Implement error handling.

\- \[ ] Add support for multiple database types.

\- \[ ] Develop a Streamlit user interface.

\- \[ ] Add automated testing.



\## Author



\*\*Namdev Gaikwad\*\*



GitHub: \[https://github.com/namdevgaikwad](https://github.com/namdevgaikwad)



