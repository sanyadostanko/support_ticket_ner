
import json
from pathlib import Path

import torch
from transformers import AutoTokenizer, AutoModelForTokenClassification
from seqeval.metrics import precision_score, recall_score, f1_score


# Пути к модели и тестовым данным
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "rubert_ner_model_v3"
DATA_PATH = BASE_DIR / "manual_bio.json"


def main():
    print("Загрузка модели...")

    tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
    model = AutoModelForTokenClassification.from_pretrained(MODEL_PATH)
    model.eval()

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model.to(device)

    print(f"Устройство: {device}")

    print("\nЗагрузка тестовых данных...")

    with open(DATA_PATH, "r", encoding="utf-8") as file:
        data = json.load(file)

    true_labels = []
    predicted_labels = []

    for index, example in enumerate(data):
        tokens = example["tokens"]
        labels = example["labels"]

        if len(tokens) != len(labels):
            raise ValueError(
                f"Ошибка в примере {index + 1}: "
                f"количество токенов не совпадает с количеством меток."
            )

        inputs = tokenizer(
            tokens,
            is_split_into_words=True,
            return_tensors="pt",
            truncation=True,
            max_length=512
        )

        word_ids = inputs.word_ids(batch_index=0)

        inputs = {key: value.to(device) for key, value in inputs.items()}

        with torch.no_grad():
            outputs = model(**inputs)

        predictions = torch.argmax(outputs.logits, dim=2)[0].cpu().tolist()

        predicted_for_example = []
        used_words = set()

        for word_id, prediction in zip(word_ids, predictions):
            if word_id is None or word_id in used_words:
                continue

            used_words.add(word_id)
            predicted_for_example.append(
                model.config.id2label[prediction]
            )

        # Учитываем только слова, которые не были обрезаны токенизатором
        actual_labels = labels[:len(predicted_for_example)]

        true_labels.append(actual_labels)
        predicted_labels.append(predicted_for_example)

    # Расчёт метрик
    precision = precision_score(true_labels, predicted_labels)
    recall = recall_score(true_labels, predicted_labels)
    f1 = f1_score(true_labels, predicted_labels)

    total_tokens = sum(len(labels) for labels in true_labels)
    correct_tokens = sum(
        true == predicted
        for true_sequence, predicted_sequence in zip(
            true_labels, predicted_labels
        )
        for true, predicted in zip(true_sequence, predicted_sequence)
    )

    accuracy = correct_tokens / total_tokens if total_tokens else 0

    print("\n========== РЕЗУЛЬТАТЫ ОЦЕНКИ ==========")
    print(f"Количество примеров: {len(data)}")
    print(f"Precision: {precision:.6f}")
    print(f"Recall:    {recall:.6f}")
    print(f"F1-score:  {f1:.6f}")
    print(f"Accuracy:  {accuracy:.6f}")


if __name__ == "__main__":
    main()
