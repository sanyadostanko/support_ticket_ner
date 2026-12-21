
from src.extractor import extract_mentions
from src.rubert_extractor import RuBERTExtractor

extractor = RuBERTExtractor()

examples = [
    "Не запускается программа Microsoft Word после обновления.",
    "В WINDOWS обнаружена ошибка при загрузке.",
    "После установки версии 16.0.17425.20176 перестал работать Microsoft Office.",
    "В Microsoft Excel и Google Chrome возникают ошибки.",
    "Ошибка 404 появляется при запуске Python версии 3.12.1."
]

for i, text in enumerate(examples, start=1):
    print(f"\nПример {i}: {text}")
    print("Baseline:", extract_mentions(text))
    print("RuBERT:", extractor.extract(text))
