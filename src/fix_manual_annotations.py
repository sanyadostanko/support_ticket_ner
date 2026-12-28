
from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_PATH = BASE_DIR / "data" / "manual_tickets_annotated.csv"


def main():
    df = pd.read_csv(INPUT_PATH).fillna("")

    additions = [
        (11, "Outlook", "PRODUCT"),
        (76, "pip", "PRODUCT"),
        (129, "Microsoft Exchange", "PRODUCT"),
        (131, "IIS", "PRODUCT"),
    ]

    new_rows = []

    for ticket_id, entity, label in additions:
        group = df[df["id"] == ticket_id]

        if group.empty:
            print(f"Обращение {ticket_id} не найдено!")
            continue

        text = str(group.iloc[0]["text"])

        start = text.find(entity)

        if start == -1:
            print(f"Сущность {entity} не найдена в обращении {ticket_id}!")
            continue

        new_rows.append({
            "id": ticket_id,
            "text": text,
            "start": start,
            "end": start + len(entity),
            "entity": entity,
            "label": label
        })

    if new_rows:
        df = pd.concat(
            [df, pd.DataFrame(new_rows)],
            ignore_index=True
        )

        df = df.sort_values(
            ["id", "start"]
        ).reset_index(drop=True)

        df.to_csv(
            INPUT_PATH,
            index=False,
            encoding="utf-8-sig"
        )

    print("Разметка обновлена!")
    print("Добавлено сущностей:", len(new_rows))
    print("Общее количество сущностей:", len(df))


if __name__ == "__main__":
    main()
