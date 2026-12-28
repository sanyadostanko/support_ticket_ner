
from pathlib import Path

import pandas as pd


DATA_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "manual_tickets.csv"
)


def main():
    df = pd.read_csv(DATA_PATH).fillna("")

    errors = []

    for _, row in df.iterrows():
        ticket_id = row["id"]
        text = str(row["text"])

        # Проверяем продукты
        products = [
            item.strip()
            for item in str(row["products"]).split(";")
            if item.strip()
        ]

        for product in products:
            if product.casefold() not in text.casefold():
                errors.append(
                    f"Обращение {ticket_id}: продукт '{product}' "
                    "не найден в тексте."
                )

        # Проверяем версии
        versions = [
            item.strip()
            for item in str(row["versions"]).split(";")
            if item.strip()
        ]

        for version in versions:
            if version.casefold() not in text.casefold():
                errors.append(
                    f"Обращение {ticket_id}: версия '{version}' "
                    "не найдена в тексте."
                )

    print("Всего обращений:", len(df))
    print("Повторяющихся ID:", df["id"].duplicated().sum())
    print("Повторяющихся текстов:", df["text"].duplicated().sum())
    print("Пустых текстов:", (df["text"].str.strip() == "").sum())

    print("\nОшибки разметки:")

    if errors:
        for error in errors:
            print("-", error)
        print("\nНайдено ошибок:", len(errors))
    else:
        print("Ошибок не обнаружено!")


if __name__ == "__main__":
    main()
