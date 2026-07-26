import anthropic

client = anthropic.Anthropic(api_key= "YOUR_API_KEY_HERE")

print("Чат бот запущен! Напиши 'выход' чтоб остановить")
while True:
    question = input("Ты: ")

    if question == "выход":
        print("Пока")
        break

    response = client.messages.create(
        model= "claude-haiku-4-5-20251001",
        max_tokens=1024,
        messages=[
            {"role": "user", "content": question}
    ]
)
    print("Ai: 0", response.content[0].text)
    print()
