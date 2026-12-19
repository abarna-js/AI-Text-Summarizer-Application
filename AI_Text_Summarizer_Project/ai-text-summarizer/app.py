import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from werkzeug.utils import secure_filename
from PyPDF2 import PdfReader
from summarizer import summarize_text
from text_processor import clean_text, count_words

load_dotenv()
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/summarize", methods=["POST"])
def summarize():
    text = request.form.get("text", "")
    upload = request.files.get("file")
    if upload and upload.filename:
        name = secure_filename(upload.filename)
        ext = name.rsplit(".", 1)[-1].lower() if "." in name else ""
        if ext not in {"txt", "pdf"}:
            return jsonify(error="Upload a TXT or PDF file."), 400
        try:
            if ext == "txt":
                text = upload.read().decode("utf-8", errors="replace")
            else:
                text = "\n".join(p.extract_text() or "" for p in PdfReader(upload).pages)
        except Exception as e:
            return jsonify(error=f"Could not read file: {e}"), 400
    text = clean_text(text)
    if not text:
        return jsonify(error="Please paste text or upload a TXT/PDF file."), 400
    if len(text) > 100000:
        return jsonify(error="Please keep the input under 100,000 characters."), 400
    length = request.form.get("length", "medium")
    if length not in {"short", "medium", "detailed"}:
        length = "medium"
    language = request.form.get("language", "same")
    try:
        result = summarize_text(text, length, language)
        return jsonify(summary=result, original_words=count_words(text), summary_words=count_words(result))
    except Exception as e:
        return jsonify(error=str(e)), 500

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
