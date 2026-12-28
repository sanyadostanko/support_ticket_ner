
import json
from pathlib import Path
from collections import Counter


def validate_file(path):
    with open(path, "r", encoding="utf-8") as file:
        tickets = json.load(file)

    errors = 0
    label_counts = Counter()

    for number, ticket in enumerate(tickets, start=1):
        tokens = ticket["tokens"]
        labels = ticket["labels"]

        if len(tokens) != len(labels):
            print(f"Ошибка: {path}, обращение {number}: "
                  "количество токенов и меток не совпадает")
            errors += 1
            continue

        previous_type = None

        for label in labels:
            label_counts[label] += 1

            if label == "O":
                previous_type = None
                continue

            if label.startswith("B-"):
                previous_type = label[2:]

            elif label.startswith("I-"):
                entity_type = label[2:]

                if previous_type != entity_type:
                    print(f"Ошибка BIO-разметки: {path}, "
                          f"обращение {number}, метка {label}")
                    errors += 1

                previous_type = entity_type

            else:
                print(f"Неизвестная метка: {label}")
                errors += 1

    print(f"\nФайл: {path}")
    print("Количество обращений:", len(tickets))
    print("Количество меток:", sum(label_counts.values()))
    print("Метки:", dict(label_counts))
    print("Количество ошибок:", errors)

    return errors


def main():
    files = [
        "data/processed/bio_train.json",
        "data/processed/bio_validation.json",
        "data/processed/bio_test.json",
        "data/processed/manual_bio.json"
    ]

    total_errors = 0

    for path in files:
        total_errors += validate_file(path)

    print("\n" + "=" * 40)

    if total_errors == 0:
        print("ПРОВЕРКА BIO-РАЗМЕТКИ ПРОЙДЕНА!")
    else:
        print("НАЙДЕНЫ ОШИБКИ:", total_errors)


if __name__ == "__main__":
    main()
