# app/ai/groq_client.py

from app.core.config import settings
from groq import Groq
from langsmith import traceable

client = Groq(api_key=settings.GROQ_API_KEY)

@traceable(name="groq_llm_call")
def run_llm(prompt: str):
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile", # The current stable 70B model
        messages=[
            {"role": "system", "content": "You are an expert SRE incident analyst."},
            {"role": "user", "content": prompt}
        ]
    )
    return completion.choices[0].message.content