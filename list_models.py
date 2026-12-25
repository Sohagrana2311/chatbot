import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
URL = "https://generativelanguage.googleapis.com/v1beta/models"

headers = {"x-goog-api-key": API_KEY}

try:
    response = requests.get(URL, headers=headers, timeout=15)
except requests.exceptions.RequestException as error:
    print("Could not connect.")
    print(error)
else:
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        models = response.json().get("models", [])
        for model in models:
            if "generateContent" in model.get("supportedGenerationMethods", []):
                print(model["name"])
    else:
        print(response.text)