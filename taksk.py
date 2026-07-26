import anthropic
client = anthropic.Anthropic(api_key="YOUR_API_KEY_HERE")
tasks = []

while True:
    print("\n1 - Добавить задачу")
    print("2 - Показать задачи")
    print("3 - Выход")
    print("4 - Спросить ИИ про задачи")
    choice = input("\nВыбеи действие: ")
    if choice == "1":
        task = input("Задача: ")
        tasks.append(task)
        print("Добавлено!")
    elif choice == "2":
        if len(tasks) == 0:
            print("Задач нет!")
        else:
            for i, task in enumerate(tasks, 1):
                print(str(i) + ". " + task)
    elif choice == "4":
        if len(tasks) == 0:
            print("Задач нет!")
        else:
            promt = "Вот мои задачи: " + str(tasks) + ". Помоги расставить приоритеты."
            response = client.messages.create(
                model="claude-haiku-4-5-20251001",
                max_tokens=1024,
                messages=[{"role": "user", "content": promt}]
            )
            print(response.content[0].text)

    elif choice == "3":
        print("Пока!")
        break
    