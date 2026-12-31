"""Runs your app with an AI chat route. Start with: python ai_chat.py"""
import json
import urllib.request
from datetime import date

from flask import jsonify, request

from app import app, df, neighborhoods

OLLAMA_URL = "http://127.0.0.1:11434/api/chat"
MODEL = "llama3.2"

SYSTEM = """You are the help assistant in a house price prediction web app.
The model is a random forest trained on house sales in Ames, Iowa, with these inputs:
overall quality (1-10), above-ground living area (sq ft), garage capacity (cars),
total basement area (sq ft), full bathrooms, year built and neighborhood.
Answer briefly in plain text. Use only the figures given under PAGE DATA for prices
exchange rates and DATASET figures for statistics, and say so if a figure is missing.
The estimate is not a valuation."""

# Summary of the dataset that app.py loads, so the chat can answer questions about it
prices = df.groupby("Neighborhood")["SalePrice"]
DATASET = json.dumps({
    "houses": len(df),
    "sale_price_usd": {
        "min": int(df["SalePrice"].min()),
        "median": int(df["SalePrice"].median()),
        "max": int(df["SalePrice"].max()),
    },
    "neighborhoods": {
        name: {"houses": int(prices.count()[name]), "median_price_usd": int(prices.median()[name])}
        for name in neighborhoods
    },
})

app.jinja_env.globals.setdefault("current_year", date.today().year)


@app.post("/chat")
def chat():
    data = request.get_json(silent=True) or {}
    question = str(data.get("question", "")).strip()[:500]
    if not question:
        return jsonify(error="Empty question"), 400

    context = json.dumps(data.get("context", {}))[:2000]
    payload = {
        "model": MODEL,
        "stream": False,
        "options": {"num_ctx": 4096},
        "messages": [
            {"role": "system", "content": f"{SYSTEM}\nDATASET: {DATASET}\nPAGE DATA: {context}"},
            {"role": "user", "content": question},
        ],
    }
    try:
        req = urllib.request.Request(
            OLLAMA_URL,
            data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=120) as response:
            reply = json.load(response)["message"]["content"]
        return jsonify(reply=reply)
    except Exception:
        app.logger.exception("AI request failed")
        return jsonify(error="AI unavailable"), 503


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)