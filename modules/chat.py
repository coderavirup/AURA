import os
import time
from dotenv import load_dotenv
from google import genai

from modules.system_prompt import SYSTEM_PROMPT
from modules.memory import add, get_history

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = "gemini-3.6-flash"


def ask_ai(prompt):

    conversation = get_history()

    full_prompt = f"""
{SYSTEM_PROMPT}

Conversation:

{conversation}

User:
{prompt}
"""

    for attempt in range(3):

        try:

            response = client.models.generate_content(
                model=MODEL,
                contents=full_prompt
            )

            reply = response.text

            add("User", prompt)
            add("AURA", reply)

            return reply

        except Exception as e:

            print(f"\nAttempt {attempt + 1} failed.")
            print(e)

            if attempt < 2:
                print("Retrying in 5 seconds...\n")
                time.sleep(5)

    return "Sorry, I'm currently unable to respond because the AI service is busy. Please try again in a few moments."