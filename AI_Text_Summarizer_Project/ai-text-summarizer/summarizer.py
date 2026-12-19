from llm_handler import generate_summary
from text_processor import split_into_chunks

def summarize_text(text, length="medium", language="same"):
    chunks = split_into_chunks(text)
    if len(chunks) == 1:
        return generate_summary(chunks[0], length, language)
    parts = [generate_summary(chunk, "detailed", language) for chunk in chunks]
    return generate_summary("\n\n".join(parts), length, language)
