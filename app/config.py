import json
import os
import urllib.request
import datetime

from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://api.openai.com/v1"
MODEL = "gpt-4o-mini"

try:
    from google.colab import userdata
    API_KEY = userdata.get("OPENAI_API_KEY")
except ImportError:
    API_KEY = os.environ["OPENAI_API_KEY"]


def chat(messages, tools=None, **params):
    params.setdefault("temperature", 0)
    body = {"model": MODEL, "messages": messages, **params}
    if tools:
        body["tools"] = tools
    request = urllib.request.Request(
        f"{BASE_URL}/chat/completions",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {API_KEY}"},
    )
    with urllib.request.urlopen(request) as response:
        return json.load(response)


TODAY = datetime.date.today().isoformat()


def plus_days(n):
    return (datetime.date.fromisoformat(TODAY) + datetime.timedelta(days=n)).isoformat()
