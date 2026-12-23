"""LLM API call."""

import json
import urllib.request

MODEL = "gemini-3.5-flash-lite"


def load_key():
    with open(".env", encoding="utf-8-sig") as f:
        for line in f:
            if line.startswith("GEMINI_API_KEY="):
                key = line.split("=", 1)[1].strip()
                if key:
                    return key
    raise SystemExit("GEMINI_API_KEY is empty or missing in .env")


def ask(question):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
    body = {"contents": [{"parts": [{"text": question}]}]}
    request = urllib.request.Request(
        url,
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": load_key()},
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        data = json.load(response)
    return data["candidates"][0]["content"]["parts"][0]["text"]


if __name__ == "__main__":
    print(ask("What is an AI agent? Answer in two lines."))
