import requests
from google.colab import userdata

# Colab Secrets-la irunthu API key edukkum
api_key = userdata.get("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing!")

host = "generativelanguage." + "googleapis.com"
url = f"https://{host}/v1beta/models/gemini-3.5-flash-lite:generateContent"

headers = {
    "x-goog-api-key": api_key,
    "Content-Type": "application/json"
}

print("=" * 48)
print("      PYTHON AI CHATBOT")
print("=" * 48)
print()

user_name = input("Enter your name: ").strip()
if not user_name:
    user_name = "User"

print(f"\nWelcome {user_name}!")
print("Ask me anything. Type 'exit' to quit.")

chat_history = []

while True:
    question = input(f"\n{user_name}: ").strip()

    if question.lower() == "exit":
        print("\nThank you for using the chatbot!")
        break

    if not question:
        continue

    chat_history.append({
        "role": "user",
        "parts": [{"text": question}]
    })

    data = {
        "systemInstruction": {
            "parts": [{"text": f"The user's name is {user_name}. Remember previous messages in this conversation."}]
        },
        "contents": chat_history
    }

    try:
        response = requests.post(
            url,
            headers=headers,
            json=data,
            timeout=120
        )

        if response.status_code != 200:
            print(f"\nError {response.status_code}: {response.text}")
            chat_history.pop()
            continue

        result = response.json()
        answer = result["candidates"][0]["content"]["parts"][0]["text"]

        print("\nAI:")
        print(answer)

        chat_history.append({
            "role": "model",
            "parts": [{"text": answer}]
        })

    except requests.exceptions.RequestException as error:
        print("\nAPI request failed:", error)
        chat_history.pop()

    except (KeyError, IndexError, TypeError):
        print("\nUnexpected API response structure.")
        chat_history.pop()
