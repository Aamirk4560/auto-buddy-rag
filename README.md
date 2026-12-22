# 🚗 Auto Buddy

A Streamlit assistant that answers car questions from the car's own manual, using retrieval-augmented generation (RAG) with LangChain.

## Features

- Upload one or more PDF manuals
- Answers name the file and page they come from
- Warns when a problem makes the car unsafe to drive

## How it works

1. The manuals are split into overlapping sections with LangChain.
2. Each section is embedded with `all-MiniLM-L6-v2` and kept in an in-memory vector store.
3. The 4 sections closest to your question are sent to a language model on Groq, which answers only from them.

## Getting started

You need Python 3.11 or newer.

```bash
git clone https://github.com/Aamirk4560/auto-buddy-rag.git
cd auto-buddy-rag
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env      # then add your API key to .env
streamlit run app.py
```

The app opens at http://localhost:8501.

## API key

The key is read from an environment variable and is never stored in the code.

| Variable | Required | Description |
|---|---|---|
| `GROQ_API_KEY` | Yes | Create one at https://console.groq.com/keys |
| `GROQ_MODEL` | No | Another [Groq model](https://console.groq.com/docs/models). The default is `openai/gpt-oss-20b` |

- **On your computer:** put the key in `.env`. Git ignores this file, so it is not uploaded.
- **On Hugging Face Spaces:** open the Space's **Settings**, then **Variables and secrets**, and add a **secret** named `GROQ_API_KEY`.
- **On Streamlit Community Cloud:** open the app's **Settings**, then **Secrets**, and add `GROQ_API_KEY = "your-key"`.

## Project structure

| File | Purpose |
|---|---|
| `app.py` | Streamlit interface and prompt |
| `rag.py` | PDF reading, search and answering |
| `llm.py` | Groq API wrapper |
| `test_rag.py`, `test_llm.py` | Tests |
| `.env.example` | Template for the API key |

## Tests

```bash
pip install pytest
python -m pytest
```

The tests need no API key and make no paid requests.

## Limitations

- Scanned manuals without selectable text are not supported.

## Author

Aamir Ali ([@Aamirk4560](https://github.com/Aamirk4560))
