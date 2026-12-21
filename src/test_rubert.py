import torch
from transformers import AutoTokenizer, AutoModelForTokenClassification

MODEL_PATH = "models/rubert_ner_model"

tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
model = AutoModelForTokenClassification.from_pretrained(MODEL_PATH)
model.eval()

text = "В Microsoft Office версии 16.0 обнаружена ошибка."

inputs = tokenizer(text, return_tensors="pt", truncation=True)

with torch.no_grad():
    outputs = model(**inputs)

predictions = torch.argmax(outputs.logits, dim=2)[0]
tokens = tokenizer.convert_ids_to_tokens(inputs["input_ids"][0])

print("Исходный текст:")
print(text)
print("\nРезультат распознавания:")

for token, prediction in zip(tokens, predictions):
    if token in tokenizer.all_special_tokens:
        continue

    label = model.config.id2label[prediction.item()]

    if token.startswith("##"):
        token = token[2:]

    print(f"{token} -> {label}")