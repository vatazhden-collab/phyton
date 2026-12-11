
import os
from google import genai

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API-ключ не найден.")
    raise SystemExit(1)

client = genai.Client(api_key=api_key)

try:
    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents="Say hello to AURA AI in one short sentence."
    )
    print("Ответ AURA:", response.text)
except Exception as error:
    print("Ошибка подключения:", error)
