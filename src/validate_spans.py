
import json

files = [
    "data/processed/train.json",
    "data/processed/validation.json",
    "data/processed/test.json"
]

total_entities = 0
errors = 0

for filename in files:
    with open(filename, "r", encoding="utf-8") as file:
        tickets = json.load(file)

    for number, ticket in enumerate(tickets, start=1):
        text = ticket["text"]

        for entity in ticket["entities"]:
            start = entity["start"]
            end = entity["end"]
            entity_text = entity["text"]

            total_entities += 1

            if text[start:end] != entity_text:
                errors += 1
                print(
                    f"Ошибка в {filename}, обращение {number}: "
                    f"{entity_text}"
                )

print("-" * 40)
print("Всего проверено упоминаний:", total_entities)
print("Количество ошибок:", errors)

if errors == 0:
    print("Проверка пройдена успешно!")
else:
    print("Найдены ошибки в разметке!")
