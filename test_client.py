import requests

while True:

    msg = input("Anda: ")

    if msg.lower()=="exit":
        break

    r = requests.post(
        "http://127.0.0.1:5000/chat",
        json={"message":msg}
    )

    print("\nAI:", r.json()["reply"], "\n")