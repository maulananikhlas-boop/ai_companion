from openai import OpenAI
from dotenv import load_dotenv
from datetime import datetime
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

now = datetime.now().strftime("%d-%m-%Y %H:%M")

history = [
 {
   "role":"system",
   "content":f"""
Kamu adalah AI companion ramah.

Waktu saat ini adalah {now}.
Jika pengguna bertanya jam atau tanggal,
gunakan informasi waktu ini.
"""
 }
]

print("AI Companion Aktif")

while True:

    user=input("Anda: ")

    if user.lower()=="exit":
        break

    history.append({
      "role":"user",
      "content":user
    })

    response=client.chat.completions.create(
      model="llama-3.3-70b-versatile",
      messages=history
    )

    reply=response.choices[0].message.content

    print("\nAI:",reply,"\n")

    history.append({
      "role":"assistant",
      "content":reply
    })