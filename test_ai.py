# Bring a tool that can read our secret file
import tomllib
# Bring Google's tool for talking to Gemini
from google import genai

# Open the secret file and read your key and model name
with open(".streamlit/secrets.toml", "rb") as file:
    secrets = tomllib.load(file)

# "Dial the phone": connect to Gemini using your key
client = genai.Client(api_key=secrets["GEMINI_API_KEY"])

# Ask a question and keep the answer
response = client.models.generate_content(
    model=secrets["GEMINI_MODEL"],
    contents="Say hello to me in one short sentence.",
)

# Show the answer on the screen
print(response.text)