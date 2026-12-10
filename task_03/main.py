import os
from dotenv import load_dotenv
from google import genai
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown

# Initialize console
console = Console()

# Load environment variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing!")

# Initialize Gemini client
client = genai.Client(api_key=api_key)

# Chatbot heading
console.print(
    Panel(
        "[bold cyan]PYTHON AI CHATBOT[/bold cyan]\n"
        "[yellow]Your Personal AI Study Assistant[/yellow]",
        border_style="cyan"
    )
)

# Get user name
name = console.input("\n[bold green]Enter your name: [/bold green]")

console.print(f"\n[bold green]Welcome {name}![/bold green]")
console.print("[yellow]Ask me anything. Type 'exit' to quit.[/yellow]")

# Create chat
chat = client.chats.create(
    model="gemini-3.8-flash"
)

# Chat loop
while True:

    question = console.input(
        f"\n[bold cyan]{name}: [/bold cyan]"
    )

    if question.lower().strip() == "exit":
        console.print(
            Panel(
                "[bold green]Thank you for using the chatbot![/bold green]",
                border_style="green"
            )
        )
        break

    try:
        prompt = f"""
        Answer the following question in a clear and professional format.

        Requirements:
        1. Give a short introduction.
        2. Use clear headings.
        3. Use numbered points or bullet points.
        4. Give simple examples if needed.
        5. Avoid unnecessary lengthy explanations.
        6. Highlight important terms.
        7. Keep the answer easy to understand.

        Question: {question}
        """

        response = chat.send_message(prompt)

        # Display formatted AI response
        console.print(
            Panel(
                Markdown(response.text),
                title="[bold green]AI RESPONSE[/bold green]",
                border_style="green",
                padding=(1, 2)
            )
        )

    except Exception as error:
        console.print(
            f"[bold red]API request failed: {error}[/bold red]"
        )
