
from pathlib import Path

import pandas as pd


# Путь к CSV-файлу
DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "manual_tickets.csv"


# Новые вручную составленные обращения
new_tickets = [
    {
        "id": 11,
        "text": "После установки Microsoft Office 2021 перестал открываться Outlook. При запуске появляется окно с сообщением об ошибке.",
        "products": "Microsoft Office",
        "versions": "2021",
    },
    {
        "id": 12,
        "text": "Пользователь жалуется, что Google Chrome закрывается сам по себе при просмотре видео.",
        "products": "Google Chrome",
        "versions": "",
    },
    {
        "id": 13,
        "text": "В Windows 10 не работает поиск в меню «Пуск» после установки обновлений.",
        "products": "Windows",
        "versions": "10",
    },
    {
        "id": 14,
        "text": "При работе с таблицами в Microsoft Excel 2019 программа зависает на несколько секунд.",
        "products": "Microsoft Excel",
        "versions": "2019",
    },
    {
        "id": 15,
        "text": "После обновления Mozilla Firefox до версии 115.0 перестали загружаться некоторые страницы.",
        "products": "Mozilla Firefox",
        "versions": "115.0",
    },
    {
        "id": 16,
        "text": "Не удаётся подключиться к серверу PostgreSQL 14.7: приложение сообщает об отказе в соединении.",
        "products": "PostgreSQL",
        "versions": "14.7",
    },
    {
        "id": 17,
        "text": "В Adobe Photoshop 2023 отсутствуют некоторые фильтры, хотя раньше они работали.",
        "products": "Adobe Photoshop",
        "versions": "2023",
    },
    {
        "id": 18,
        "text": "После обновления Python до версии 3.11.6 перестал запускаться проект.",
        "products": "Python",
        "versions": "3.11.6",
    },
    {
        "id": 19,
        "text": "Visual Studio Code не видит установленные расширения после переноса настроек на другой компьютер.",
        "products": "Visual Studio Code",
        "versions": "",
    },
    {
        "id": 20,
        "text": "В Opera версии 102.0.4880.78 страницы отображаются некорректно.",
        "products": "Opera",
        "versions": "102.0.4880.78",
    },
    {
        "id": 21,
        "text": "После установки Windows 11 перестал работать звук в приложениях.",
        "products": "Windows",
        "versions": "11",
    },
    {
        "id": 22,
        "text": "Microsoft Word не сохраняет документы в формате DOCX. Версия программы — 16.0.",
        "products": "Microsoft Word",
        "versions": "16.0",
    },
    {
        "id": 23,
        "text": "При распаковке большого архива в 7-Zip возникает ошибка контрольной суммы.",
        "products": "7-Zip",
        "versions": "",
    },
    {
        "id": 24,
        "text": "В Google Chrome и Mozilla Firefox не работает авторизация на корпоративном портале.",
        "products": "Google Chrome;Mozilla Firefox",
        "versions": "",
    },
    {
        "id": 25,
        "text": "После перехода на PostgreSQL 16.2 запросы к базе данных стали выполняться значительно медленнее.",
        "products": "PostgreSQL",
        "versions": "16.2",
    },
    {
        "id": 26,
        "text": "Adobe Photoshop версии 25.1 аварийно завершается при попытке сохранить изображение.",
        "products": "Adobe Photoshop",
        "versions": "25.1",
    },
    {
        "id": 27,
        "text": "На компьютере установлены Python 3.10.8 и Visual Studio Code. Интерпретатор Python не определяется редактором.",
        "products": "Python;Visual Studio Code",
        "versions": "3.10.8",
    },
    {
        "id": 28,
        "text": "Microsoft Excel версии 16.0.17029 перестал корректно отображать формулы в некоторых ячейках.",
        "products": "Microsoft Excel",
        "versions": "16.0.17029",
    },
    {
        "id": 29,
        "text": "После обновления Windows до версии 10 система начала перезагружаться без предупреждения.",
        "products": "Windows",
        "versions": "10",
    },
    {
        "id": 30,
        "text": "В Mozilla Firefox версии 118.0.2 перестали воспроизводиться видео на нескольких сайтах.",
        "products": "Mozilla Firefox",
        "versions": "118.0.2",
    },
]


def main():
    # Читаем существующие данные
    df = pd.read_csv(DATA_PATH)

    # Подготавливаем новые данные
    new_df = pd.DataFrame(new_tickets)

    # Проверяем, нет ли уже таких ID
    existing_ids = set(df["id"].dropna().astype(int))
    new_ids = set(new_df["id"])

    duplicates = existing_ids.intersection(new_ids)

    if duplicates:
        raise ValueError(
            f"Эти ID уже существуют в файле: {sorted(duplicates)}. "
            "Повторное добавление отменено."
        )

    # Объединяем старые и новые обращения
    df = pd.concat([df, new_df], ignore_index=True)

    # Сохраняем все записи
    df.to_csv(DATA_PATH, index=False, encoding="utf-8-sig")

    print("Новые обращения успешно добавлены!")
    print("Всего обращений:", len(df))
    print("Добавлено новых обращений:", len(new_df))


if __name__ == "__main__":
    main()
