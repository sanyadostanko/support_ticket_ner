
import pandas as pd

DATA_PATH = "data/manual_tickets.csv"

df = pd.read_csv(DATA_PATH).fillna("")

for index, row in df.iterrows():
    text = row["text"]
    products = [
        item.strip()
        for item in row["products"].split(";")
        if item.strip()
    ]
    versions = [
        item.strip()
        for item in row["versions"].split(";")
        if item.strip()
    ]

    # Заменяем полное название Windows Server на название продукта.
    if "Windows Server" in text:
        products = [
            "Windows Server" if item.startswith("Windows Server ") else item
            for item in products
        ]

        # Добавляем год редакции или номер сборки,
        # если он ещё не указан среди версий.
        import re

        matches = re.findall(
            r"Windows Server (2016|2019|2022)",
            text
        )

        for version in matches:
            if version not in versions:
                versions.append(version)

    # Удаляем возможные повторы, сохраняя порядок.
    products = list(dict.fromkeys(products))
    versions = list(dict.fromkeys(versions))

    df.at[index, "products"] = ";".join(products)
    df.at[index, "versions"] = ";".join(versions)

df.to_csv(DATA_PATH, index=False, encoding="utf-8-sig")

print("Разметка Windows Server обновлена!")
print("Всего обращений:", len(df))
