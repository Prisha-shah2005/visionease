# app/agents/summarize_agent.py
from app.config import OPENAI_API_KEY, LLM_MODEL
from openai import OpenAI

client = OpenAI(api_key=OPENAI_API_KEY)

def summarize_text(text: str, max_sentences: int = 3) -> str:
    """
    Summarize text in a clear and simple way.
    """
    prompt = (
        f"Summarize the following text in at most {max_sentences} short sentences, "
        "using simple and clear language:\n\n"
        f"{text}"
    )

    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": "You summarize text for accessibility."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.3,
    )
    return response.choices[0].message.content.strip()
