
from pathlib import Path
from collections import Counter

import pandas as pd

from rubert_extractor import RuBERTExtractor


BASE_DIR = Path(__file__).resolve().parent.parent

ANNOTATIONS_PATH = (
    BASE_DIR / "data" / "manual_tickets_annotated.csv"
)


def calculate_metrics(true_entities, predicted_entities):
    tp = sum((true_entities & predicted_entities).values())
    fp = sum((predicted_entities - true_entities).values())
    fn = sum((true_entities - predicted_entities).values())

    precision = tp / (tp + fp) if tp + fp else 0
    recall = tp / (tp + fn) if tp + fn else 0

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall
        else 0
    )

    return precision, recall, f1, tp, fp, fn


def main():
    df = pd.read_csv(ANNOTATIONS_PATH).fillna("")

    extractor = RuBERTExtractor()

    true_entities = Counter()
    predicted_entities = Counter()

    for ticket_id, group in df.groupby("id", sort=True):
        text = str(group.iloc[0]["text"])

        # Правильные сущности из ручной разметки.
        for _, row in group.iterrows():
            label = str(row["label"])
            entity = str(row["entity"]).casefold()

            true_entities[(ticket_id, label, entity)] += 1

        # Предсказания модели.
        predictions = extractor.extract(text)

        for product in predictions["product"]:
            predicted_entities[
                (ticket_id, "PRODUCT", product.casefold())
            ] += 1

        for version in predictions["version"]:
            predicted_entities[
                (ticket_id, "VERSION", version.casefold())
            ] += 1

    print("Количество обращений:", df["id"].nunique())
    print("Количество правильных сущностей:", sum(true_entities.values()))
    print(
        "Количество предсказанных сущностей:",
        sum(predicted_entities.values())
    )

    for label in ["PRODUCT", "VERSION"]:
        true_by_label = Counter({
            key: count
            for key, count in true_entities.items()
            if key[1] == label
        })

        predicted_by_label = Counter({
            key: count
            for key, count in predicted_entities.items()
            if key[1] == label
        })

        precision, recall, f1, tp, fp, fn = calculate_metrics(
            true_by_label,
            predicted_by_label
        )

        print(f"\n{label}:")
        print(f"Precision: {precision:.4f}")
        print(f"Recall:    {recall:.4f}")
        print(f"F1-score:  {f1:.4f}")
        print(f"TP: {tp}, FP: {fp}, FN: {fn}")

    precision, recall, f1, tp, fp, fn = calculate_metrics(
        true_entities,
        predicted_entities
    )

    print("\nОбщий результат:")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1-score:  {f1:.4f}")
    print(f"TP: {tp}, FP: {fp}, FN: {fn}")


if __name__ == "__main__":
    main()
