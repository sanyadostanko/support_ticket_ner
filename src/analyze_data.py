import json
from collections import Counter


def analyze_dataset():
    with open("data/generated_tickets.json", "r", encoding="utf-8") as file:
        tickets = json.load(file)

    print("АНАЛИЗ НАБОРА ДАННЫХ")
    print("-" * 40)

    print("Всего обращений:", len(tickets))

    label_counts = Counter()
    empty_tickets = 0
    texts = []

    for ticket in tickets:
        text = ticket.get("text", "")

        if not text.strip():
            empty_tickets += 1

        texts.append(text.strip().lower())

        for entity in ticket.get("entities", []):
            label_counts[entity.get("label", "UNKNOWN")] += 1

    print("Упоминаний PRODUCT:", label_counts["PRODUCT"])
    print("Упоминаний VERSION:", label_counts["VERSION"])
    print("Пустых обращений:", empty_tickets)

    duplicates = len(texts) - len(set(texts))
    print("Повторяющихся обращений:", duplicates)


if __name__ == "__main__":
    analyze_dataset()