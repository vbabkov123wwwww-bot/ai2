import os


from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client=OpenAI(api_key=os.getenv("AI_API_KEY"))
MODEL = "gpt-4o-mini"

responses = client.chat.completions.create(
    model=MODEL,
    messages=[
        {
            "role":"user",
            "content":input("user: ")

        }
    ]
)
print(responses)