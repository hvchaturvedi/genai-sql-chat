from fastapi import FastAPI
from pydantic import BaseModel
from langchain_groq import ChatGroq
from langchain_community.utilities import SQLDatabase
import os
import re
import ast

# ---------------- APP ----------------
app = FastAPI()

# ---------------- DB ----------------
db = SQLDatabase.from_uri("sqlite:///demo.db")

# ---------------- LLM ----------------
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise RuntimeError("GROQ_API_KEY not found in environment")

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key=api_key,
    temperature=0
)

# ---------------- Request Model ----------------
class Query(BaseModel):
    question: str

# ---------------- SQL Cleaner ----------------
def clean_sql(sql: str) -> str:
    if not sql:
        return ""

    # remove markdown
    sql = sql.replace("```sql", "").replace("```", "")

    # remove explanation text if model hallucinated
    sql = sql.split(";")[0] + ";"

    return sql.strip()

# ---------------- Convert DB Output ----------------
def parse_sql_result(raw):
    """
    Converts LangChain SQLDatabase.run() output into clean JSON rows
    """
    if raw is None:
        return []

    # if already list
    if isinstance(raw, list):
        return raw

    # if string -> convert "[('A',), ('B',)]"
    if isinstance(raw, str):
        try:
            parsed = ast.literal_eval(raw)

            rows = []
            for row in parsed:
                if isinstance(row, tuple):
                    rows.append(list(row))
                else:
                    rows.append([row])

            return rows

        except Exception:
            return [[raw]]

    return [[str(raw)]]

# ---------------- Core Logic ----------------
def ask_db(question: str):
    try:
        schema = db.get_table_info()

        prompt = f"""
Generate valid SQLite SQL.

STRICT RULES:
- Only SELECT queries
- SQLite syntax
- Use double quotes for columns with spaces
- Return ONLY SQL
- No explanation
- No markdown

Schema:
{schema}

Question:
{question}
"""

        # ---- LLM call ----
        response = llm.invoke(prompt)
        sql = clean_sql(response.content)

        # ---- Validate SQL ----
        if not sql:
            return {"error": "Empty SQL generated", "sql_attempted": sql}

        forbidden = ["DROP", "DELETE", "UPDATE", "INSERT", "ALTER"]
        if any(word in sql.upper() for word in forbidden):
            return {"error": "Unsafe SQL blocked", "sql_attempted": sql}

        # ---- Execute ----
        raw_result = db.run(sql)
        clean_result = parse_sql_result(raw_result)

        return {
            "sql": sql,
            "result": clean_result
        }

    except Exception as e:
        return {"error": f"SQL execution failed: {str(e)}"}

# ---------------- Routes ----------------
@app.post("/ask")
def query(q: Query):
    return ask_db(q.question)

@app.get("/")
def home():
    return {"status": "GenAI SQL backend running"}
