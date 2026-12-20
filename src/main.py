from extractor import extract_mentions


def main():
    print("Система извлечения упоминаний продуктов и версий ПО")
    print("-" * 50)

    # Получаем текст от пользователя
    ticket_text = input("Введите текст обращения: ")

    if not ticket_text.strip():
        print("Ошибка: текст обращения не должен быть пустым.")
        return

    # Извлекаем названия продуктов и версии
    result = extract_mentions(ticket_text)

    print("\nРезультат извлечения:")
    print("Продукты:", result["PRODUCT"])
    print("Версии:", result["VERSION"])


if __name__ == "__main__":
    main()