import json

# Загружаем обращения из файла
with open("data/tickets.json", "r", encoding="utf-8") as file:
    tickets = json.load(file)

errors = 0

# Проверяем каждое обращение
for number, ticket in enumerate(tickets, start=1):
    text = ticket["text"]

    for entity in ticket["entities"]:
        entity_text = entity["text"]
        label = entity["label"]

        if entity_text not in text:
            print(f"Ошибка в обращении №{number}: {entity_text}")
            errors += 1

        if label not in ["PRODUCT", "VERSION"]:
            print(f"Неизвестная метка: {label}")
            errors += 1

# Выводим результат
if errors == 0:
    print("Проверка завершена успешно!")
else:
    print("Количество ошибок:", errors)

print("Проверено обращений:", len(tickets))