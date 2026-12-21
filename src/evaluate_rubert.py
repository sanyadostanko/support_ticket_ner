
import json
from collections import Counter

from src.rubert_extractor import RuBERTExtractor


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


with open("data/processed/test.json", "r", encoding="utf-8") as file:
    test_data = json.load(file)

extractor = RuBERTExtractor()

true_entities = Counter()
predicted_entities = Counter()

for ticket in test_data:
    for entity in ticket["entities"]:
        true_entities[(entity["label"], entity["text"])] += 1

    predictions = extractor.extract(ticket["text"])

    for product in predictions["product"]:
        predicted_entities[("PRODUCT", product)] += 1

    for version in predictions["version"]:
        predicted_entities[("VERSION", version)] += 1

print(f"Количество тестовых тикетов: {len(test_data)}")

for label in ["PRODUCT", "VERSION"]:
    true_by_label = Counter({
        key: count
        for key, count in true_entities.items()
        if key[0] == label
    })

    predicted_by_label = Counter({
        key: count
        for key, count in predicted_entities.items()
        if key[0] == label
    })

    precision, recall, f1, tp, fp, fn = calculate_metrics(
        true_by_label, predicted_by_label
    )

    print(f"\n{label}:")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1-score:  {f1:.4f}")
    print(f"TP: {tp}, FP: {fp}, FN: {fn}")

precision, recall, f1, tp, fp, fn = calculate_metrics(
    true_entities, predicted_entities
)

print("\nОбщий результат:")
print(f"Precision: {precision:.4f}")
print(f"Recall:    {recall:.4f}")
print(f"F1-score:  {f1:.4f}")
print(f"TP: {tp}, FP: {fp}, FN: {fn}")
