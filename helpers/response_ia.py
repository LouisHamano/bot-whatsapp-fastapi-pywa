import requests

async def response_ia(pregunta):
    url = "http://localhost:11434/api/generate"

    payload = {
        "model": "llama3",
        "prompt": pregunta,
        "stream": False
    }

    response = requests.post(url, json=payload)

    data = response.json()
    return data["response"]