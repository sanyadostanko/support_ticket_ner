
import json
import re
from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent

ANNOTATIONS_PATH = (
    BASE_DIR / "data" / "manual_tickets_annotated.csv"
)

OUTPUT_PATH = (
    BASE_DIR / "data" / "processed" / "manual_bio.json"
)

# Такой же способ разбиения текста используется в RuBERTExtractor.
TOKEN_PATTERN = r"\w+(?:[.-]\w+)*|[^\w\s]"


def convert_ticket(text, annotations):
    matches = list(re.finditer(TOKEN_PATTERN, text))

    tokens = []
    labels = []

    spans = annotations.sort_values("start").to_dict("records")

    for match in matches:
        token = match.group()
        token_start = match.start()
        token_end = match.end()

        label = "O"

        for span in spans:
            start = int(span["start"])
            end = int(span["end"])
            entity_type = span["label"]

            # Токен полностью находится внутри сущности.
            if start <= token_start and token_end <= end:
                previous_tokens = [
                    m for m in matches
                    if start <= m.start() < token_start
                    and m.end() <= end
                ]

                prefix = "B-" if not previous_tokens else "I-"
                label = prefix + entity_type
                break

            # Токен пересекает границу сущности.
            if token_start < end and token_end > start:
                raise ValueError(
                    f"Токен '{token}' пересекает границу сущности "
                    f"'{text[start:end]}'."
                )

        tokens.append(token)
        labels.append(label)

    return {
        "tokens": tokens,
        "labels": labels
    }


def main():
    df = pd.read_csv(ANNOTATIONS_PATH).fillna("")

    tickets = []

    for ticket_id, group in df.groupby("id", sort=True):
        text = str(group.iloc[0]["text"])

        annotation_texts = group["text"].astype(str).unique()

        if len(annotation_texts) != 1:
            raise ValueError(
                f"Обращение {ticket_id}: разные тексты в аннотациях."
            )

        result = convert_ticket(text, group)
        tickets.append(result)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
        json.dump(tickets, file, ensure_ascii=False, indent=2)

    print("BIO-разметка успешно создана!")
    print("Количество обращений:", len(tickets))
    print(
        "Количество токенов:",
        sum(len(ticket["tokens"]) for ticket in tickets)
    )
    print("Файл:", OUTPUT_PATH)


if __name__ == "__main__":
    main()
