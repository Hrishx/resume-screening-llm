# Resume Screening LLM

An AI-powered resume screening system built using FastAPI, Ollama, and LLMs.

## Features

- Resume parsing from PDF
- Job description analysis
- Skill matching
- Eligibility prediction
- Match score generation
- LLM-powered reasoning

## Tech Stack

- Python
- FastAPI
- Ollama
- Qwen2.5
- PDFPlumber

## Project Structure

``` id="d3u9l4"
resume-screening-llm/
│
├── app.py
├── parser.py
├── prompts.py
├── screening.py
└── requirements.txt
```

## Run Project

```bash id="3v3mww"
pip install -r requirements.txt
uvicorn app:app --reload
```

## API Endpoint

``` id="39t1r0"
POST /screen
```

## Future Improvements

- Streamlit UI
- Vector search integration
- Better scoring system
- Multi-resume ranking