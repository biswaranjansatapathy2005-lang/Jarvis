# list_gemini_models.py
from google.genai import Client

# Initialize the Gemini client with your API key from .env
client = Client()

# Fetch all available models
models = client.list_models()

print("Supported Gemini Models for Realtime / Speech:")
for model in models:
    # Only show models with Realtime / bidiGenerateContent capability
    if "bidiGenerateContent" in model.capabilities or "realtime" in model.capabilities:
        print(f"- {model.name} | Capabilities: {model.capabilities}")
