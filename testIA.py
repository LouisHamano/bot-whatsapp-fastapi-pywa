import requests

# Instalar llama3: https://ollama.com/download/windows
# Comando: ollama run llama3

while(True):
    pregunta = input("¿Qué quieres preguntar a la IA? ")
    url = "http://localhost:11434/api/generate"

    payload = {
        "model": "llama3",
        "prompt": pregunta,
        "stream": False
    }

    response = requests.post(url, json=payload)

    data = response.json()
    print(data["response"])