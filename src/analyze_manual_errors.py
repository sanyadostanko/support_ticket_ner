
from pathlib import Path
from collections import Counter

import pandas as pd

from rubert_extractor import RuBERTExtractor


BASE_DIR = Path(__file__).resolve().parent.parent

ANNOTATIONS_PATH = (
    BASE_DIR / "data" / "manual_tickets_annotated.csv"
)

OUTPUT_PATH = (
    BASE_DIR / "data" / "manual_errors.csv"
)


def main():
    df = pd.read_csv(ANNOTATIONS_PATH).fillna("")
    extractor = RuBERTExtractor()

    errors = []

    for ticket_id, group in df.groupby("id", sort=True):
        text = str(group.iloc[0]["text"])

        true_entities = Counter()

        for _, row in group.iterrows():
            true_entities[(
                str(row["label"]),
                str(row["entity"]).casefold()
            )] += 1

        predictions = extractor.extract(text)

        predicted_entities = Counter()

        for product in predictions["product"]:
            predicted_entities[(
                "PRODUCT",
                product.casefold()
            )] += 1

        for version in predictions["version"]:
            predicted_entities[(
                "VERSION",
                version.casefold()
            )] += 1

        missing = true_entities - predicted_entities
        extra = predicted_entities - true_entities

        if missing or extra:
            errors.append({
                "id": ticket_id,
                "text": text,
                "missing": "; ".join(
                    f"{label}: {entity} (кол-во: {count})"
                    for (label, entity), count
                    in sorted(missing.items())
                ),
                "extra": "; ".join(
                    f"{label}: {entity} (кол-во: {count})"
                    for (label, entity), count
                    in sorted(extra.items())
                )
            })

    result = pd.DataFrame(errors)

    result.to_csv(
        OUTPUT_PATH,
        index=False,
        encoding="utf-8-sig"
    )

    print("Анализ ошибок завершён!")
    print("Всего обращений:", df["id"].nunique())
    print("Обращений с ошибками:", len(result))
    print("Файл отчёта:", OUTPUT_PATH)

    if not result.empty:
        print("\nПервые 10 обращений с ошибками:")
        print(
            result.head(10)[
                ["id", "missing", "extra"]
            ].to_string(index=False)
        )


if __name__ == "__main__":
    main()
