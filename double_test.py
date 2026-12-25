from ask_gemini import ask_gemini, get_text, add_message

history = []
add_message(history, "user", "My name is Sohag.")
add_message(history, "user", "What is my name?")

data = ask_gemini(history)
if data is not None:
    print(get_text(data))