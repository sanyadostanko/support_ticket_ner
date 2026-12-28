
import re
import torch
from transformers import AutoTokenizer, AutoModelForTokenClassification


class RuBERTExtractor:
    def __init__(self, model_path="models/rubert_ner_model_v3"):
        self.tokenizer = AutoTokenizer.from_pretrained(model_path)
        self.model = AutoModelForTokenClassification.from_pretrained(model_path)
        self.model.eval()

    def extract(self, text):
        # Разбиваем исходный текст на слова, числа и знаки пунктуации.
        matches = list(re.finditer(r"\w+(?:[.-]\w+)*|[^\w\s]", text))
        words = [match.group() for match in matches]

        inputs = self.tokenizer(
            words,
            is_split_into_words=True,
            return_tensors="pt",
            truncation=True
        )

        with torch.no_grad():
            outputs = self.model(**inputs)

        predictions = torch.argmax(outputs.logits, dim=2)[0]
        word_ids = inputs.word_ids(batch_index=0)

        # Для каждого исходного слова берём метку первого подслова.
        word_labels = {}
        for word_id, prediction in zip(word_ids, predictions):
            if word_id is not None and word_id not in word_labels:
                word_labels[word_id] = self.model.config.id2label[
                    prediction.item()
                ]

        entities = {
            "product": [],
            "version": []
        }

        current_type = None
        start_index = None
        end_index = None

        def save_entity():
            nonlocal current_type, start_index, end_index

            if current_type is not None:
                value = text[start_index:end_index].strip()
                if value:
                    entities[current_type].append(value)

            current_type = None
            start_index = None
            end_index = None

        for word_id, match in enumerate(matches):
            label = word_labels.get(word_id, "O")

            if label == "O":
                save_entity()
                continue

            if label == "B-PRODUCT":
                save_entity()
                current_type = "product"
                start_index = match.start()
                end_index = match.end()

            elif label == "I-PRODUCT" and current_type == "product":
                end_index = match.end()

            elif label == "B-VERSION":
                save_entity()
                current_type = "version"
                start_index = match.start()
                end_index = match.end()

            elif label == "I-VERSION" and current_type == "version":
                end_index = match.end()

            else:
                save_entity()

        save_entity()

        return entities
