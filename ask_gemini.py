import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-flash-lite-latest"
# MODEL = "no-such-model"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"


def ask_gemini(history):
    headers = {"x-goog-api-key": API_KEY, "Content-Type": "application/json"}
    body = {"contents": history}

    try:
        response = requests.post(URL, headers=headers, json=body, timeout=60)
    except requests.exceptions.RequestException as error:
        print("Could not connect. Please check your internet and try again.")
        print(f"Error: {error}")
        return None

    if response.status_code != 200:
        print(f"Server returned an error: {response.status_code}")
        print(response.text)
        return None
    return response.json()

def get_text(data):
    if data is None:
        return None
    try:
        return data["candidates"][0]["content"]["parts"][0]["text"]
    except (KeyError, IndexError) as e:
        print(f"Error extracting text from response: {e}")
        return None
def add_message(history, role, text):
    history.append({"role": role, "parts": [{"text": text}]})

def main():
    if API_KEY is None:
        print("GEMINI_API_KEY not found in .env")
        return
    history = []
    print("Chatbot ready. Type 'quit' to exit.")
    while True:
        question = input("\nYou: ").strip()
        if question == "quit":
            break
        if question == "":
            continue
        add_message(history, "user", question)
        data = ask_gemini(history)
        if data is None:
            history.pop()  # Remove the last user message if the request failed    
        else:
            text = get_text(data)
            if text is not None:
                print(f"Bot: {text}")
                add_message(history, "model", text)
            else:
                print("Bot: (no answer)")
                history.pop()

if __name__ == "__main__":
    main()
