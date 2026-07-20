# Directions — ai-language-translator

## What this is
Multilingual AI forge: translate, localize tone, and produce a glossary for any text blob or file.

## Setup
1. `python -m venv .venv && source .venv/bin/activate`
2. `pip install -r requirements.txt`
3. `cp .env.example .env` → `OPENAI_API_KEY`

## Run
```bash
python -m src.main forge "Hello world" --to es --to fr --to ja
python -m src.main forge --file notes.txt --to de --tone formal
```

## API keys
| Variable | Required | Source |
|----------|----------|--------|
| OPENAI_API_KEY | Yes | https://platform.openai.com/api-keys |
