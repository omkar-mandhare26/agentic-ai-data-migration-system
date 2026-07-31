# Agentic AI Database Migration System

## Objective

* Build an AI-powered database assistant for MongoDB using Natural Language
* Generate and execute MongoDB queries from user prompts
* Automate MongoDB to MySQL data migration using AI
* Generate MySQL schemas automatically from MongoDB documents
* Build an interactive Streamlit application with User/Admin access control

---

## Project Structure

```text
.
├── agent/
├── assets/
├── config/
├── database/
├── executor/
├── llm/
├── rag/
├── schema/
├── sources/
├── transformer/
├── .env.example
├── .gitignore
├── app.py
├── README.md
└── requirements.txt
```

---

## Repository

GitHub Repository:  
https://github.com/omkar-mandhare26/agentic-ai-data-migration-system

---

## Database

MongoDB Dataset (sample_mflix):  
https://www.mongodb.com/docs/manual/sample-data/sample-mflix/

---

## Project Setup & Execution

### Step 1: Clone Repository

```bash
git clone https://github.com/omkar-mandhare26/agentic-ai-data-migration-system
cd agentic-ai-data-migration-system
```

---

### Step 2: Create Virtual Environment

```bash
python -m venv venv

# macOS / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

---

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Step 4: Configure Environment Variables

Create a `.env` file in the project root and add:

```env
OPENAI_API_KEY=OPENAI_API_KEY
MONGODB_URI=MONGODB_URI
MYSQL_URI=MYSQL_URI
```

---

### Step 5: Run the Application

```bash
streamlit run app.py
```

---

## Access the App

```
http://localhost:8501
```

---

## Screenshots

### Streamlit Dashboard

<p align="center">
  <img src="assets/streamlit-dashboard.png" alt="Streamlit Dashboard Screenshot" width="700">
</p>

### MongoDB Atlas collection access

<p align="center">
  <img src="assets/mongodb.png" alt="MongoDB Atlas collection access" width="700">
</p>

### MySQL table creation and inserted records

<p align="center">
  <img src="assets/mysql.png" alt="MySQL table creation and inserted records" width="700">
</p>