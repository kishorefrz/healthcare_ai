# Healthcare RAG Bot

A Retrieval-Augmented Generation (RAG) bot that answers general health questions from a document. It gives no diagnosis and always shows a disclaimer.

## How it works
1. Split `health.txt` into chunks
2. Store the chunks in Chroma (vector database)
3. Find the chunks closest to the question
4. Send those chunks and the question to Gemini, which answers only from that context

## Tech
Python, FastAPI, Chroma, Google Gemini API, HTML/JS

## Run it
```bash
pip install fastapi uvicorn chromadb google-genai pypdf
export GEMINI_API_KEY="your_key"
python search_demo.py
uvicorn api:app --reload
```
Open http://127.0.0.1:8000/