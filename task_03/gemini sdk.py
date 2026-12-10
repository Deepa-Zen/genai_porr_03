import os
from dotenv import load_dotenv
from google import genai

# Step 1: Load environment variables
load_dotenv()

# Step 2: Get API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing!")

# Step 3: Create Gemini client
client = genai.Client(api_key=api_key)

# Step 4: Ask a question
question = "Explain machine learning in simple words."

response = client.interactions.create(
    model="gemini-3.8-flash",
    input=question
)

# Step 5: Display the answer
print("\nAI Study Assistant:")
print(response.output_text)