# AI Text Summarizer
A Flask web application that summarizes pasted text, TXT files, and text-based PDFs using the OpenAI API.

## Features
- Text input and TXT/PDF upload
- Short, Medium, and Detailed summary formats
- Same-as-input language, English, Tamil, Hindi, French, Spanish, and German
- Original and summary word counts
- Copy and Clear buttons
- Loading indicator and error handling
- Splits long documents into smaller sections
- Prompt instructs the model to use only the supplied content

## Requirements
Python 3.10+ and an OpenAI API key with API access.

## Run on Windows
1. Extract the ZIP and open Command Prompt in the extracted folder.
2. Run `python -m venv .venv`
3. Run `.venv\\Scripts\\activate`
4. Run `pip install -r requirements.txt`
5. Copy `.env.example` to `.env`.
6. Open `.env` and replace `your_api_key_here` with your own API key. Never upload `.env` to GitHub.
7. Run `python app.py`
8. Open `http://127.0.0.1:5000` in your browser.

## Run on macOS/Linux
Run `python3 -m venv .venv`, then `source .venv/bin/activate`, then `pip install -r requirements.txt`. Copy `.env.example` to `.env`, add your API key, run `python app.py`, and open `http://127.0.0.1:5000`.

## Project structure
- `app.py`: Flask server and upload handling
- `summarizer.py`: summary workflow and long-text handling
- `llm_handler.py`: OpenAI API integration and prompts
- `text_processor.py`: text cleanup, word count, chunking
- `templates/index.html`: web page
- `static/style.css`: styling
- `static/script.js`: browser interactions
- `data/sample_articles.txt`: sample input
- `tests/test_cases.md`: manual test cases

## GitHub
Upload the project files but do not upload `.env` or your API key. Keep `.env.example`.

## Notes
API use may incur charges. Scanned/image-only PDFs need OCR first. Upload limit is 16 MB; text limit is 100,000 characters. This starter is intended for local learning/demo use; add security and rate limiting before public deployment.
