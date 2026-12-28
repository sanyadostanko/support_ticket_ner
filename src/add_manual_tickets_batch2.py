
from pathlib import Path
import pandas as pd

DATA_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "manual_tickets.csv"
)

tickets = [
    (31, "После обновления MICROSOFT WORD до версии 16.0.17425.20176 документы перестали открываться.", "Microsoft Word", "16.0.17425.20176"),
    (32, "В Google Chrome версии 121.0.6167.85 и Mozilla Firefox версии 122.0 не работает загрузка файлов.", "Google Chrome;Mozilla Firefox", "121.0.6167.85;122.0"),
    (33, "При запуске программы появляется ошибка 404. Используется Microsoft Excel версии 16.0.", "Microsoft Excel", "16.0"),
    (34, "На рабочем компьютере установлены Windows 11 и Python 3.12.2. После обновления перестали запускаться скрипты.", "Windows;Python", "11;3.12.2"),
    (35, "Пользователь сообщает, что в 7-Zip не открываются архивы размером более 2 ГБ.", "7-Zip", ""),
    (36, "После установки PostgreSQL 15.6 база данных перестала принимать подключения от приложения.", "PostgreSQL", "15.6"),
    (37, "В Visual Studio Code версии 1.85.2 перестала работать отладка Python-приложений.", "Visual Studio Code", "1.85.2"),
    (38, "Adobe Photoshop не сохраняет изображения. Ошибка возникает при обработке файлов размером 500 МБ.", "Adobe Photoshop", ""),
    (39, "В OPERA версии 105.0.4970.21 некорректно отображаются изображения на сайтах.", "Opera", "105.0.4970.21"),
    (40, "После обновления Windows до версии 10.0.19045 перестал работать сетевой принтер.", "Windows", "10.0.19045"),
    (41, "Microsoft Excel и Microsoft Word зависают при открытии документов. На компьютере установлена версия Microsoft Office 2021.", "Microsoft Excel;Microsoft Word;Microsoft Office", "2021"),
    (42, "При запуске Python появляется сообщение об ошибке 3.12.1. Пользователь не уверен, что это номер установленной версии.", "Python", ""),
    (43, "Mozilla Firefox версии 123.0 перестал запоминать пароли после перезапуска.", "Mozilla Firefox", "123.0"),
    (44, "В Google Chrome не работает расширение для корпоративной почты. Код ошибки — 502.", "Google Chrome", ""),
    (45, "После обновления PostgreSQL до версии 16.1 запросы выполняются медленнее. В журнале найдено 15 ошибок.", "PostgreSQL", "16.1"),
    (46, "На компьютере установлены Adobe Photoshop 24.7 и Adobe Photoshop 25.0. После обновления перестали работать фильтры.", "Adobe Photoshop", "24.7;25.0"),
    (47, "В Microsoft Word версии 16.0.17029.20108 пропала возможность вставлять изображения.", "Microsoft Word", "16.0.17029.20108"),
    (48, "Пользователь работает в Windows и сообщает об ошибке с кодом 11 при запуске приложения.", "Windows", ""),
    (49, "После установки Python 3.11.7 и PostgreSQL 15.5 перестал работать скрипт выгрузки данных.", "Python;PostgreSQL", "3.11.7;15.5"),
    (50, "В Visual Studio Code не открывается терминал. Проблема появилась после изменения настроек.", "Visual Studio Code", ""),
    (51, "В Google Chrome версии 120.0.6099.130 и версии 121.0.6167.85 наблюдается разное поведение при загрузке страниц.", "Google Chrome", "120.0.6099.130;121.0.6167.85"),
    (52, "При работе с таблицей на 1500 строк Microsoft Excel неожиданно завершает работу.", "Microsoft Excel", ""),
    (53, "В Mozilla Firefox версии 124.0 перестал работать доступ к микрофону на сайтах.", "Mozilla Firefox", "124.0"),
    (54, "После обновления Windows 11 до сборки 22631.3155 компьютер перестал подключаться к Wi-Fi.", "Windows", "11;22631.3155"),
    (55, "В 7-Zip версии 24.00 не удаётся создать архив с паролем.", "7-Zip", "24.00"),
    (56, "Adobe Photoshop и Microsoft Excel установлены на одном компьютере. После обновления Windows возникли проблемы с запуском обеих программ.", "Adobe Photoshop;Microsoft Excel;Windows", ""),
    (57, "В Python версии 3.12.0 возникает ошибка при импорте библиотеки. Код ошибки — 120.", "Python", "3.12.0"),
    (58, "Opera и Google Chrome не отображают страницы внутреннего портала. Проблема появилась после обновления браузеров.", "Opera;Google Chrome", ""),
    (59, "В PostgreSQL версии 14.10 обнаружена проблема с восстановлением резервной копии.", "PostgreSQL", "14.10"),
    (60, "Microsoft Office 365 перестал активироваться после переустановки Windows 10.", "Microsoft Office 365;Windows", "10"),
]


def main():
    df = pd.read_csv(DATA_PATH).fillna("")

    new_df = pd.DataFrame(
        tickets,
        columns=["id", "text", "products", "versions"]
    )

    duplicates = set(df["id"].astype(int)) & set(new_df["id"])

    if duplicates:
        raise ValueError(
            f"Такие ID уже существуют: {sorted(duplicates)}. "
            "Добавление отменено."
        )

    result = pd.concat([df, new_df], ignore_index=True)
    result.to_csv(DATA_PATH, index=False, encoding="utf-8-sig")

    print("Вторая партия успешно добавлена!")
    print("Всего обращений:", len(result))
    print("Добавлено:", len(new_df))


if __name__ == "__main__":
    main()
