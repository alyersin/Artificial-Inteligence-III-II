import requests

OLLAMA_URL = "http://localhost:11434/api/chat"

messages = [
    {
        "role": "system",
        "content": "You are a polite university assistant, answer clearly and concisely, answer in English unless told otherwise"
    }
]

print("Ollama_bot 3.2")

while True:
    userInput = input("user: ")

    if userInput.lower() == "exit":
        print("Ollama_bot: Conversation ended")
        break

    messages.append({
        "role": "user",
        "content": userInput
    })

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3.2",
            "messages": messages,
            "stream": False
        }
    )

    data = response.json()
    botReply = data["message"]["content"]

    print("Ollama_bot:", botReply)

    messages.append({
        "role": "assistant",
        "content": botReply
    })