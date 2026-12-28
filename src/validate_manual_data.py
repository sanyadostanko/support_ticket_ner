
from pathlib import Path

import pandas as pd


# Путь к файлу с ручными обращениями
DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "manual_tickets.csv"


def main():
    # Загружаем данные
    df = pd.read_csv(DATA_PATH)

    # Проверяем наличие необходимых столбцов
    required_columns = ["id", "text", "products", "versions"]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Отсутствует обязательный столбец: {column}")

    # Проверяем данные
    print("Количество обращений:", len(df))
    print("Количество пустых текстов:", df["text"].isna().sum())
    print("Количество повторяющихся текстов:", df["text"].duplicated().sum())
    print("Количество пустых идентификаторов:", df["id"].isna().sum())

    # Считаем количество обращений с продуктами и версиями
    df["products"] = df["products"].fillna("")
    df["versions"] = df["versions"].fillna("")

    products_count = (df["products"].str.strip() != "").sum()
    versions_count = (df["versions"].str.strip() != "").sum()

    print("Обращений с указанными продуктами:", products_count)
    print("Обращений с указанными версиями:", versions_count)

    print("\nПроверка завершена.")


if __name__ == "__main__":
    main()
