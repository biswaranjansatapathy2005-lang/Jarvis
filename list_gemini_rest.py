import os
import requests

API_KEY = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
URL = "https://generativelanguage.googleapis.com/v1beta/models"

if not API_KEY:
    raise ValueError("Please set GOOGLE_API_KEY or GEMINI_API_KEY in .env")

response = requests.get(
    URL,
    headers={"x-goog-api-key": API_KEY}
)

if response.status_code != 200:
    print("Error:", response.status_code, response.text)
else:
    data = response.json()
    models = data.get("models", [])
    print("Available Models:")
    for m in models:
        name = m.get("name")
        capabilities = m.get("supportedGenerationMethods", [])
        print(f"- {name} | methods: {capabilities}")
