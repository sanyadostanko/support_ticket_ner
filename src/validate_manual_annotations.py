
from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "manual_tickets_annotated.csv"


def main():
    df = pd.read_csv(DATA_PATH).fillna("")
    errors = []

    for ticket_id, group in df.groupby("id"):
        text = group.iloc[0]["text"]
        spans = []

        for _, row in group.iterrows():
            start = int(row["start"])
            end = int(row["end"])
            entity = str(row["entity"])
            label = str(row["label"])

            if start < 0 or end > len(text) or start >= end:
                errors.append(
                    f"Обращение {ticket_id}: "
                    f"неверные границы {start}:{end}."
                )
                continue

            actual_text = text[start:end]

            if actual_text != entity:
                errors.append(
                    f"Обращение {ticket_id}: "
                    f"ожидалось '{entity}', найдено '{actual_text}'."
                )

            if label not in ["PRODUCT", "VERSION"]:
                errors.append(
                    f"Обращение {ticket_id}: "
                    f"неизвестная метка '{label}'."
                )

            spans.append((start, end, entity, label))

        spans.sort()

        for previous, current in zip(spans, spans[1:]):
            if current[0] < previous[1]:
                errors.append(
                    f"Обращение {ticket_id}: "
                    f"пересечение '{previous[2]}' и '{current[2]}'."
                )

    print("Количество сущностей:", len(df))
    print("Количество обращений:", df["id"].nunique())
    print("\nОшибки проверки:")

    if errors:
        for error in errors:
            print("-", error)
        print("\nВсего ошибок:", len(errors))
    else:
        print("Ошибок границ и пересечений не обнаружено!")


if __name__ == "__main__":
    main()
