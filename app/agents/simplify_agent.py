# app/agents/simplify_agent.py
from app.config import OPENAI_API_KEY, LLM_MODEL
from openai import OpenAI

client = OpenAI(api_key=OPENAI_API_KEY)

def simplify_text(text: str, level: str = "simple") -> str:
    """
    Simplify the input text into easier language.
    level: "simple" or "very_simple"
    """
    if level == "very_simple":
        instruction = (
            "Rewrite the text using very short sentences and very simple words. "
            "This is for someone with dyslexia or low reading ability. "
            "Don't remove important meaning."
        )
    else:
        instruction = (
            "Rewrite the text in simpler language and shorter sentences, "
            "but keep all important meaning."
        )

    prompt = f"{instruction}\n\nText:\n{text}"

    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": "You simplify text for accessibility."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.3,
    )
    return response.choices[0].message.content.strip()
