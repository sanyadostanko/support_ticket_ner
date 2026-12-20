
import json
import re
from pathlib import Path


def convert_ticket(ticket):
    text = ticket["text"]
    entities = ticket["entities"]

    tokens = []
    labels = []

    # Разбиваем текст на слова и знаки препинания
    for match in re.finditer(r"\w+(?:[.-]\w+)*|[^\w\s]", text):
        token = match.group()
        token_start = match.start()
        token_end = match.end()

        label = "O"

        for entity in entities:
            start = entity["start"]
            end = entity["end"]

            # Проверяем, пересекается ли слово с сущностью
            if token_start < end and token_end > start:
                label_name = entity["label"]

                # Начало или продолжение сущности
                if token_start <= start:
                    label = f"B-{label_name}"
                else:
                    label = f"I-{label_name}"

                break

        tokens.append(token)
        labels.append(label)

    return {
        "tokens": tokens,
        "labels": labels
    }


def main():
    splits = ["train", "validation", "test"]

    for split in splits:
        input_path = Path(f"data/processed/{split}.json")
        output_path = Path(f"data/processed/bio_{split}.json")

        with open(input_path, "r", encoding="utf-8") as file:
            tickets = json.load(file)

        converted = [convert_ticket(ticket) for ticket in tickets]

        with open(output_path, "w", encoding="utf-8") as file:
            json.dump(converted, file, ensure_ascii=False, indent=4)

        print(f"{split}: обработано {len(converted)} обращений")

    print("\nПреобразование в BIO завершено!")


if __name__ == "__main__":
    main()
