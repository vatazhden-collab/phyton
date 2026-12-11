
import os
import json
from google import genai


class AuraBrain:
    def __init__(self, name="AURA"):
        self.name = name
        self.memory_file = "aura_memory.json"
        self.memory = self.load_memory()

        self.client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY")
        )

    def load_memory(self):
        try:
            with open(self.memory_file, "r", encoding="utf-8") as file:
                return json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def save_memory(self):
        with open(self.memory_file, "w", encoding="utf-8") as file:
            json.dump(
                self.memory,
                file,
                ensure_ascii=False,
                indent=4
            )

    def remember(self, role, message):
        self.memory.append({
            "role": role,
            "message": message
        })
        self.save_memory()

    def think(self, message):
        self.remember("user", message)

        try:
            response = self.client.models.generate_content(
                model="gemini-3.1-flash-lite",
                contents=message
            )

            answer = response.text or "Я не смогла сформировать ответ."
            self.remember("assistant", answer)
            return answer

        except Exception as error:
            return f"Пока не могу ответить. Ошибка: {error}"


if __name__ == "__main__":
    aura = AuraBrain()

    print("AURA: Привет! Я готова общаться. Напиши 'выход' для завершения.")

    while True:
        message = input("Ты: ")

        if message.strip().lower() == "выход":
            print("AURA: До встречи!")
            break

        answer = aura.think(message)
        print("AURA:", answer)
