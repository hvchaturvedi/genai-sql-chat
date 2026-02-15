GenAI Text-to-SQL Chat

Natural language interface for querying relational databases using Large Language Models.

This project allows non-technical users to interact with a SQL database using plain English questions.
The system converts questions → SQL → executes → returns structured results instantly.

Table of Contents

Project Overview

Features

Tech Stack

Installation

Usage

Architecture

Example Queries

Evaluation

Future Improvements

License

Project Overview

Many organizations store business data inside SQL databases, but most employees cannot write SQL queries.

This application acts as an AI data analyst.

Users ask:

"What was the budget of Product 12?"

The system:

Understands the question

Generates SQL using an LLM

Executes it safely

Displays structured results

Allows CSV download

The project demonstrates practical usage of Generative AI for enterprise data accessibility.

Features

Natural Language → SQL generation

Automatic schema understanding

SQL safety guard (blocks DELETE / DROP / UPDATE)

Structured table output

CSV export

Local demo database (runs instantly)

FastAPI backend + Streamlit UI

Works without manual SQL writing

Tech Stack

Backend

FastAPI

LangChain

Groq LLM (Llama 3.1)

SQLDatabase toolkit

Frontend

Streamlit

Database

SQLite demo database

Other

Prompt Engineering

Output parsing

Safety validation layer

Installation

Clone repository

git clone https://github.com/hvchaturvedi/genai-sql-chat.git
cd genai-sql-chat


Install dependencies

pip install -r requirements.txt


Set API key

Windows:

setx GROQ_API_KEY "your_key_here"


Linux / Mac:

export GROQ_API_KEY="your_key_here"


Create demo database

python create_demo_db.py


Run backend

uvicorn backend:app --reload


Run UI

streamlit run app.py


Open in browser:

http://localhost:8501

Usage

Ask questions like:

List all customers

What is the total Line Total for Geiss Company

Show customer with index 1

What was the budget of Product 12

Show all regions

Total sales per product

The system automatically generates SQL and displays results.

Architecture

User Question
↓
LLM Prompt Engineering
↓
SQL Generation
↓
SQL Safety Guard
↓
Database Execution
↓
Structured Output Rendering

Components:
| Component       | Role                |
| --------------- | ------------------- |
| Streamlit       | User interface      |
| FastAPI         | API layer           |
| LLM             | Query generation    |
| SQLDatabase     | Execution engine    |
| Cleaner + Guard | Prevent bad queries |

Example

Input

What is the total Line Total for Geiss Company


Generated SQL

SELECT SUM("Line Total")
FROM sales_order
WHERE "Customer Name Index" =
(SELECT "Customer Index" FROM customers WHERE "Customer Names" = 'Geiss Company');


Output
Structured table + downloadable CSV

Evaluation

The system is evaluated based on:

SQL correctness

Execution success rate

Safety validation

Response latency

Usability for non-technical users

Future Improvements

Multi-database support (PostgreSQL, MySQL)

Conversation memory

RAG over database documentation

Query explanation mode

Authentication layer

Cloud deployment

Cost-aware query generation

Semantic caching

License

MIT License
