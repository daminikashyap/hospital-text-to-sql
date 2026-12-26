import tomllib            # reads the secret file
from google import genai  # talks to Gemini

with open(".streamlit/secrets.toml", "rb") as file:
    secrets = tomllib.load(file)
client = genai.Client(api_key=secrets["GEMINI_API_KEY"])

# The schema: table names and their column headings (no patient data)
schema = """
patients(patient_id, name, age, gender, city)
doctors(doctor_id, name, department)
appointments(appointment_id, patient_id, doctor_id, appointment_date)
bills(bill_id, appointment_id, amount, status)
"""

# Wait for you to type a question
question = input("Ask your question: ")

# The prompt: instructions + schema + your question
prompt = f"""You write SQLite queries.
Use only these tables:
{schema}
Reply with one SELECT query only, with no explanation.
Question: {question}"""

response = client.models.generate_content(
    model=secrets["GEMINI_MODEL"], contents=prompt
)
print(response.text)      # show the SQL the AI wrote