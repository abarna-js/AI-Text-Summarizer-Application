import os
from openai import OpenAI

PROMPTS = {
    "short": "Write a very brief summary in 2-4 sentences with only the central idea and essential facts.",
    "medium": "Write a clear summary including the main ideas and important supporting details.",
    "detailed": "Write a comprehensive but concise summary preserving important facts, explanations, arguments, and conclusions."
}

def generate_summary(text, length="medium", language="same"):
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if not key:
        raise RuntimeError("OPENAI_API_KEY is missing. Copy .env.example to .env, add your API key, and restart.")
    language_rule = "Use the same language as the input." if language == "same" else f"Write in {language}."
    prompt = ("You are an accurate summarizer. Use only information in the supplied text; do not invent facts. "
              + PROMPTS.get(length, PROMPTS["medium"]) + " " + language_rule
              + "\n\nTEXT:\n" + text)
    client = OpenAI(api_key=key)
    response = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
    )
    answer = response.choices[0].message.content
    if not answer:
        raise RuntimeError("The AI returned an empty summary. Please try again.")
    return answer.strip()
