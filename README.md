# 🧠 GenAI Text-to-SQL Chat

> Ask your database questions in plain English. The AI understands → writes SQL → runs it → shows results.

A production-style Generative AI application that allows non-technical users to interact with relational databases without writing SQL queries.

---

## ✨ What This Project Does

Instead of writing SQL like:

```sql
SELECT SUM("Line Total")
FROM sales_order
WHERE "Customer Name Index" = (
    SELECT "Customer Index" 
    FROM customers 
    WHERE "Customer Names" = 'Geiss Company'
);
```

Users can simply ask:

> **"What is the total Line Total for Geiss Company?"**

And instantly get a structured table + downloadable CSV.

---

## 🚀 Features

- 🗣 **Natural language to SQL conversion**
- 🧠 **LLM-powered schema understanding**
- 🛡 **SQL safety guard** (blocks DELETE / DROP / UPDATE)
- 📊 **Structured table results**
- 📥 **CSV download support**
- ⚡ **Fast response** using Groq LLM
- 🌐 **FastAPI backend** + Streamlit UI
- 🧪 **Local demo database** (runs instantly)

---

## 🧱 Tech Stack

| Layer        | Technology      |
|--------------|-----------------|
| LLM          | Groq Llama-3.1  |
| Backend      | FastAPI         |
| AI Framework | LangChain       |
| Database     | SQLite          |
| Frontend     | Streamlit       |
| Validation   | Custom SQL Guard|

---

## 🖥 Architecture

```
User Question
     ↓
Prompt Engineering
     ↓
LLM Generates SQL
     ↓
SQL Safety Validator
     ↓
Database Execution
     ↓
Structured Result
     ↓
Streamlit UI
```

---

## 📦 Installation

### 1. Clone repository

```bash
git clone https://github.com/hvchaturvedi/genai-sql-chat.git
cd genai-sql-chat
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set API key

**Windows:**
```cmd
setx GROQ_API_KEY "your_key_here"
```

**Linux / Mac:**
```bash
export GROQ_API_KEY="your_key_here"
```

### 4. Create demo database

```bash
python create_demo_db.py
```

### 5. Run backend

```bash
uvicorn backend:app --reload
```

### 6. Run frontend

```bash
streamlit run app.py
```

### 7. Open browser

Navigate to: **http://localhost:8501**

---

## 💬 Example Queries

Try asking:

- ✅ List all customers
- ✅ Show customer with index 1
- ✅ What was the budget of Product 12
- ✅ What is total sales for Geiss Company
- ✅ Show all regions
- ✅ Total sales per product

---

## 📊 Example Output

### Generated SQL

```sql
SELECT "Customer Names"
FROM customers
WHERE "Customer Index" = 1;
```

### Result

| Customer Names |
|----------------|
| Geiss Company  |

---

## 🧪 Evaluation Metrics

- ✓ SQL accuracy
- ✓ Execution success rate
- ✓ Response latency
- ✓ Safety validation
- ✓ User usability

---

## 🔮 Future Improvements

- [ ] Multi-database support (Postgres/MySQL)
- [ ] Conversational memory
- [ ] RAG over database docs
- [ ] Query explanation mode
- [ ] Cloud deployment
- [ ] Role-based authentication

---

## 🛡 Safety Layer

The system automatically blocks harmful queries:

```sql
DROP TABLE
DELETE FROM
UPDATE table
INSERT INTO
ALTER TABLE
```

**Prevents database corruption while still allowing analytics queries.**

---

## 📁 Project Structure

```
genai-sql-chat/
├── backend.py
├── app.py
├── create_demo_db.py
├── demo.db
├── requirements.txt
└── README.md
```

---

## 🎯 Why This Project Matters

**This is not just a chatbot.**

It demonstrates:

- ⚙️ Tool-augmented LLM reasoning
- 📝 Prompt engineering
- 🔍 Structured output parsing
- 🛡 AI safety constraints
- 🏗 End-to-end GenAI application design

**A practical AI data analyst for real business use-cases.**

---

## 📄 License

MIT License

---

## 👨‍💻 Author
Harsh Vardhan Chaturvedi
