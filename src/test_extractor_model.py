from rubert_extractor import RuBERTExtractor

extractor = RuBERTExtractor()

tickets = [
    "После обновления Microsoft Office до версии 16.0 возникла ошибка.",
    "В Microsoft Word версии 16.0.14332 не работает основная функция.",
    "При использовании Microsoft Excel версии 120.0 обнаружена проблема.",
    "Пользователь сообщает о сбое в Microsoft Office версии 15.4."
]

for i, text in enumerate(tickets, start=1):
    result = extractor.extract(text)

    print(f"\nТикет {i}:")
    print(text)
    print("Результат:", result)