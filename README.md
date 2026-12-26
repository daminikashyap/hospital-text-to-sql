# Hospital Data Assistant (Text-to-SQL)

Ask questions about hospital data in plain English. An AI model writes the SQL,
the app checks it and shows the answer. All data is made up.

## Problem
Managers need quick answers from data but often cannot write SQL.

## How it works
Question -> Gemini writes SQL -> Safety check -> Read-only SQLite -> Answer

## Tools
Python, Streamlit, Google Gemini API, SQLite, sqlglot

## Safety
- Only one read query is allowed
- Only four approved tables can be used
- The database is opened as read-only
- The API key is kept out of the code

## Run it
1. pip install -r requirements.txt
2. python create_database.py
3. Add GEMINI_API_KEY and GEMINI_MODEL to .streamlit/secrets.toml
4. python -m streamlit run app.py

## Limitations and next steps
- Learning project, not ready for real patient data
- No user login or activity logs yet
- AI answers can be wrong; more accuracy tests are needed





---

## 🚀 Live Application

Try the deployed Hospital Data Assistant:

[Open Hospital Data Assistant](https://hospital-text-to-sql-wcj7yz84ndeyoiekhavrq8.streamlit.app/)
