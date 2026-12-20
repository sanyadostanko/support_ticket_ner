
import json
import random
from pathlib import Path

random.seed(42)

PRODUCTS = [
    "Microsoft Office",
    "Windows",
    "Google Chrome",
    "Mozilla Firefox",
    "Visual Studio Code",
    "PostgreSQL",
    "Python",
    "Microsoft Excel",
    "Microsoft Word",
    "Adobe Photoshop",
    "Opera",
    "7-Zip"
]

VERSIONS = [
    "16.0.17425.20176",
    "16.0.14332",
    "11.0",
    "10.0",
    "120.0.6099.110",
    "115.0",
    "122.0",
    "1.85.0",
    "1.90.2",
    "15.4",
    "3.12.1",
    "2.4.0"
]

TEMPLATES = [
    "После обновления {product} до версии {version} возникла ошибка.",
    "Пользователь сообщает о сбое в {product} версии {version}.",
    "После установки {product} {version} программа перестала запускаться.",
    "В {product} версии {version} не работает основная функция.",
    "При запуске {product} {version} появляется сообщение об ошибке.",
    "После обновления до {version} в программе {product} возникли проблемы.",
    "Не удаётся корректно использовать {product} версии {version}.",
    "В {product} {version} наблюдается неожиданное завершение работы.",
    "После установки версии {version} программа {product} работает медленно.",
    "Пользователь не может открыть файлы через {product} {version}.",
    "В работе {product} версии {version} обнаружена неисправность.",
    "После обновления {product} до {version} перестали работать некоторые функции.",
    "При работе с {product} {version} регулярно возникают ошибки.",
    "Программа {product} версии {version} зависает при запуске.",
    "После перехода на {product} {version} появилась проблема с загрузкой.",
    "Требуется проверить ошибку в {product} версии {version}.",
    "В версии {version} программы {product} обнаружен сбой.",
    "После переустановки {product} версии {version} проблема сохранилась.",
    "Пользователь жалуется на нестабильную работу {product} {version}.",
    "При обновлении {product} до версии {version} произошла ошибка.",
    "При использовании {product} версии {version} возникла техническая проблема.",
    "После запуска {product} {version} пользователь столкнулся с неисправностью.",
    "В процессе работы {product} версии {version} произошёл сбой.",
    "Необходимо устранить неполадку в {product} {version}.",
    "Пользователь обнаружил ошибку после обновления {product} до {version}.",
]


def create_ticket(template, product, version):
    text = template.format(
        product=product,
        version=version
    )

    entities = []

    product_start = text.find(product)
    version_start = text.find(version)

    if product_start != -1:
        entities.append({
            "text": product,
            "label": "PRODUCT",
            "start": product_start,
            "end": product_start + len(product)
        })

    if version_start != -1:
        entities.append({
            "text": version,
            "label": "VERSION",
            "start": version_start,
            "end": version_start + len(version)
        })

    return {
        "text": text,
        "entities": entities
    }


def main():
    tickets = []
    used_texts = set()

    while len(tickets) < 3000:
        product = random.choice(PRODUCTS)
        version = random.choice(VERSIONS)
        template = random.choice(TEMPLATES)

        ticket = create_ticket(template, product, version)

        if ticket["text"] not in used_texts:
            used_texts.add(ticket["text"])
            tickets.append(ticket)

    output_path = Path("data/generated_tickets.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(tickets, file, ensure_ascii=False, indent=4)

    print("Датасет успешно создан!")
    print("Количество обращений:", len(tickets))
    print("Файл:", output_path)


if __name__ == "__main__":
    main()
