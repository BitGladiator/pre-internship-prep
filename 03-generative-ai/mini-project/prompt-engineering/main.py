import os
from dotenv import load_dotenv
from google import genai
from prompt_builder import build_prompt


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found")


client = genai.Client(api_key=api_key)


topic = input("Enter topic: ")
task = input("What should Gemini explain? ")


prompt = build_prompt(topic, task)


response = client.interactions.create(
    model="gemini-3.6-flash",
    input=prompt
)


print("\nGEMINI RESPONSE")
print(response.output_text)
