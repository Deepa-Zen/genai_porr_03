import os

import requests
from dotenv import load_dotenv


def get_api_key():
    try:
        from google.colab import userdata

        api_key = userdata.get("GROQ_API_KEY")
        if not api_key:
            api_key = userdata.get("GEMINI_API_KEY")
        provider = "groq" if api_key and api_key.startswith("gsk_") else "gemini"
    except (ImportError, ModuleNotFoundError):
        load_dotenv()
        api_key = os.getenv("GROQ_API_KEY")
        provider = "groq"
        if not api_key:
            api_key = os.getenv("GEMINI_API_KEY")
            provider = "gemini"

    if not api_key:
        raise ValueError(
            "API key is missing. Add GROQ_API_KEY or GEMINI_API_KEY "
            "to Colab Secrets or to the local .env file."
        )

    return api_key, provider


def main():
    api_key, provider = get_api_key()

    if provider == "groq":
        model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
        url = "https://api.groq.com/openai/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        }
    else:
        model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash-lite")
        url = (
            "https://generativelanguage.googleapis.com/v1beta/models/"
            f"{model}:generateContent"
        )
        headers = {
            "x-goog-api-key": api_key,
            "Content-Type": "application/json",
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

        if provider == "groq":
            chat_history.append({
                "role": "user",
                "content": question,
            })
            data = {
                "model": model,
                "messages": [
                    {
                        "role": "system",
                        "content": (
                            f"The user's name is {user_name}. "
                            "Remember previous messages in this conversation."
                        ),
                    },
                    *chat_history,
                ],
            }
        else:
            chat_history.append({
                "role": "user",
                "parts": [{"text": question}],
            })
            data = {
                "systemInstruction": {
                    "parts": [
                        {
                            "text": (
                                f"The user's name is {user_name}. "
                                "Remember previous messages in this conversation."
                            )
                        }
                    ]
                },
                "contents": chat_history,
            }

        try:
            response = requests.post(
                url,
                headers=headers,
                json=data,
                timeout=120,
            )

            if response.status_code != 200:
                print(f"\nError {response.status_code}: {response.text}")
                chat_history.pop()
                continue

            result = response.json()
            if provider == "groq":
                answer = result["choices"][0]["message"]["content"]
            else:
                answer = result["candidates"][0]["content"]["parts"][0]["text"]

            print("\nAI:")
            print(answer)

            if provider == "groq":
                chat_history.append({
                    "role": "assistant",
                    "content": answer,
                })
            else:
                chat_history.append({
                    "role": "model",
                    "parts": [{"text": answer}],
                })

        except requests.exceptions.RequestException as error:
            print("\nAPI request failed:", error)
            chat_history.pop()

        except (KeyError, IndexError, TypeError):
            print("\nUnexpected API response structure.")
            chat_history.pop()


if __name__ == "__main__":
    main()
