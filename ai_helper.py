import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

def get_ai_suggestion(prediction):

    prompt = f"""
Accident Risk: {prediction}

Explain this accident risk.

Give:
1. Reason
2. Safety Tips
3. Prevention

Keep the answer short and simple.
"""

    try:
        response = client.chat.completions.create(
            model="meta-llama/llama-3.3-70b-instruct:free",
            messages=[
                {
                    "role": "system",
                    "content": "You are a road safety assistant. Give short and practical road safety advice."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            max_tokens=200,
            temperature=0.5
        )

        return response.choices[0].message.content

    except Exception as e:
        print(f"Error getting AI suggestion: {e}")
        return "Sorry, I couldn't generate a suggestion at this time."