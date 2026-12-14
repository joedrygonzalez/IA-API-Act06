import requests

url = "http://localhost:11434/api/chat"
modelo = "qwen3:4b"

def chat(historial):
    data = {
        "model": modelo,
        "messages": historial,
        "steam": False
    }
    response = requests.post(url, json=data)
    data = response.json()
    return data["message"]["content"]

def exec_xat():
    sys_msg = {
        "role": "system",
        "content": (
            "Ets un entrenador profesional de futbol."
            "Respon de forma amable i breu sobre conceptes tècnics de futbol, estratègies, alineacions, tàctiques..."
        ),
    }

    historial = [sys_msg]

    print("Has entrat al xat. Escriu 'SORTIR' per tornar al menú principal.")

    while True:
        text = input("\nTu: ").strip()

        if not text:
            continue

        if text.upper() in ("SORTIR", "SALIR"):
            print("Sortint del xat...")
            break

        historial.append({"role": "user", "content": text})

        try:
            resposta = crida_chat(historial)
        except requests.exceptions.RequestException as e:
            print(f"Error en comunicar amb Ollama: {e}")
            historial.pop()
            continue

        print(f"Assistent: {resposta}")

        historial.append({"role": "assistant", "content": resposta})

if __name__ == "__main__":
    exec_xat()