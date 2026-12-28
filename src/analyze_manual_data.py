
from pathlib import Path

import pandas as pd


DATA_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "manual_tickets.csv"
)


def main():
    df = pd.read_csv(DATA_PATH).fillna("")

    # Разделяем продукты из одной ячейки на отдельные строки
    products = (
        df["products"]
        .str.split(";")
        .explode()
        .str.strip()
    )

    products = products[products != ""]

    # Подсчитываем частоту продуктов
    product_counts = products.value_counts()

    print("Количество обращений:", len(df))
    print(
        "Обращений с продуктами:",
        (df["products"].str.strip() != "").sum()
    )
    print(
        "Обращений с версиями:",
        (df["versions"].str.strip() != "").sum()
    )

    print("\nКоличество упоминаний каждого продукта:")
    print(product_counts.to_string())

    print("\nРаспределение по наличию версии:")
    print(
        df["versions"]
        .apply(lambda value: "Версия указана" if value.strip() else "Версия отсутствует")
        .value_counts()
        .to_string()
    )


if __name__ == "__main__":
    main()
