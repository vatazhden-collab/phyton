

print("================================")
print("           AURA AI")
print("================================")
print("Привет! Я AURA.")
print("Напиши 'выход', чтобы завершить разговор.")
print()

name = input("Как тебя зовут? ")
print(f"\nПриятно познакомиться, {name}!")

while True:
    message = input("\nТы: ")

    if message.lower() == "выход":
        print("AURA: До встречи! Продолжим развиваться.")
        break

    elif "привет" in message.lower():
        print(f"AURA: Привет, {name}! Как твои дела?")

    elif "как дела" in message.lower():
        print("AURA: Всё отлично! Я готова продолжать обучение.")

    elif "кто ты" in message.lower():
        print("AURA: Я AURA — твой будущий AI-помощник.")

    else:
        print("AURA: Я пока не знаю, что ответить. Но мы можем это улучшить!")
