
from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "manual_tickets.csv"
OUTPUT_PATH = BASE_DIR / "data" / "manual_tickets_annotated.csv"


def find_occurrences(text, entity):
    """Находит все вхождения сущности в тексте."""
    positions = []
    start = 0
    text_lower = text.casefold()
    entity_lower = entity.casefold()

    while True:
        index = text_lower.find(entity_lower, start)

        if index == -1:
            break

        positions.append((index, index + len(entity)))
        start = index + len(entity)

    return positions


def main():
    df = pd.read_csv(DATA_PATH).fillna("")
    annotations = []
    errors = []

    for _, row in df.iterrows():
        ticket_id = row["id"]
        text = str(row["text"])

        for column, label in [
            ("products", "PRODUCT"),
            ("versions", "VERSION"),
        ]:
            entities = [
                item.strip()
                for item in str(row[column]).split(";")
                if item.strip()
            ]

            for entity in entities:
                positions = find_occurrences(text, entity)

                if not positions:
                    errors.append(
                        f"Обращение {ticket_id}: "
                        f"'{entity}' не найдено."
                    )
                    continue

                for start, end in positions:
                    annotations.append({
                        "id": ticket_id,
                        "text": text,
                        "start": start,
                        "end": end,
                        "entity": text[start:end],
                        "label": label,
                    })

    if errors:
        print("Обнаружены проблемы:")
        for error in errors:
            print("-", error)

        print("\nВсего проблем:", len(errors))
        print("Файл аннотаций не создан.")
        return

    result = pd.DataFrame(annotations)
    result = result.sort_values(
        by=["id", "start"]
    ).reset_index(drop=True)

    result.to_csv(
        OUTPUT_PATH,
        index=False,
        encoding="utf-8-sig"
    )

    print("Разметка успешно создана!")
    print("Количество обращений:", len(df))
    print("Количество сущностей:", len(result))
    print("Файл:", OUTPUT_PATH)


if __name__ == "__main__":
    main()
