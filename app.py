import pandas as pd                      # shows rows as a neat table
import streamlit as st                   # builds the web page
from google import genai                 # talks to Gemini

from run_sql import run_query            # your file that runs SQL
from safety import clean_sql, is_safe    # your guard

# The schema: what is inside the database
SCHEMA = """
patients(patient_id, name, age, gender, city)
doctors(doctor_id, name, department)
appointments(appointment_id, patient_id, doctor_id, appointment_date)
bills(bill_id, appointment_id, amount, status)
department is a column in the doctors table. There is NO departments table.
doctors.department values: Cardiology, Neurology, Orthopedics, Pediatrics
bills.status values: Paid, Pending
dates are written as YYYY-MM-DD
"""

# Send the question to Gemini and get SQL back
def ask_ai(question):
    client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
    prompt = f"""You write SQLite queries.
Use only these tables:
{SCHEMA}
Reply with one SELECT query only, with no explanation.
Question: {question}"""
    response = client.models.generate_content(
        model=st.secrets["GEMINI_MODEL"], contents=prompt
    )
    return clean_sql(response.text)

st.title("🏥 Hospital Data Assistant")             # page heading
st.caption("Ask in English. All data is made up.")

question = st.text_input("Your question", max_chars=300)   # the question box

if st.button("Ask"):                                # when Ask is clicked
    if not question.strip():
        st.warning("Please type a question.")
    else:
        try:                                        # try, and catch problems
            sql = ask_ai(question)
            st.code(sql, language="sql")            # show the SQL
            if is_safe(sql):                        # guard checks it
                columns, rows = run_query(sql)      # run it, read-only
                st.dataframe(pd.DataFrame(rows, columns=columns))
            else:
                st.error("Blocked: only reading hospital data is allowed.")
        except Exception:                           # no crash, just a message
            st.error("Sorry, I could not answer that. Please try again.")