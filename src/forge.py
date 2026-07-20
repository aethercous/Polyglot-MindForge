from __future__ import annotations
import json
from openai import OpenAI
from .config import OPENAI_API_KEY, OPENAI_MODEL

def forge_text(text: str, targets: list[str], tone: str = "neutral") -> dict:
    if not OPENAI_API_KEY:
        raise RuntimeError("OPENAI_API_KEY missing — see DIRECTIONS.md")
    client = OpenAI(api_key=OPENAI_API_KEY)
    langs = ", ".join(targets)
    prompt = (
        f"Translate the source into languages: {langs}. Tone: {tone}. "
        "Return JSON: {\"translations\": {\"lang\": \"text\"}, \"glossary\": [{\"term\": \"\", \"notes\": \"\"}], "
        "\"detected_source_lang\": \"\"}.\n\nSOURCE:\n" + text[:10000]
    )
    resp = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": "You are Polyglot MindForge, a localization agent."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
        response_format={"type": "json_object"},
    )
    return json.loads(resp.choices[0].message.content or "{}")
