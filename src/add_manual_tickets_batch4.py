
from pathlib import Path
import pandas as pd

DATA_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "manual_tickets.csv"
)

tickets = [
    (91, "После обновления Microsoft Office 2021 перестал запускаться Microsoft Word.", "Microsoft Office;Microsoft Word", "2021"),
    (92, "В Windows 11 версии 23H2 перестала работать панель задач.", "Windows", "11;23H2"),
    (93, "Microsoft Excel версии 16.0.17425.20176 не открывает документы, полученные по электронной почте.", "Microsoft Excel", "16.0.17425.20176"),
    (94, "После установки Windows Server 2022 перестала запускаться служба резервного копирования.", "Windows Server 2022", ""),
    (95, "В Microsoft Office 365 не работает синхронизация документов с облачным хранилищем.", "Microsoft Office 365", ""),
    (96, "На компьютере установлены Windows 10 и Windows 11. После обновления возникли проблемы с драйверами.", "Windows", "10;11"),
    (97, "В Microsoft PowerPoint версии 16.0 перестали воспроизводиться встроенные видеоролики.", "Microsoft PowerPoint", "16.0"),
    (98, "После обновления Microsoft Outlook до версии 2402 перестала работать отправка писем.", "Microsoft Outlook", "2402"),
    (99, "В Windows 10 возникает ошибка с кодом 0x80070005 при установке обновлений.", "Windows", "10"),
    (100, "Microsoft Word и Microsoft Excel версии 16.0.17531.20120 перестали открывать документы с сетевого диска.", "Microsoft Word;Microsoft Excel", "16.0.17531.20120"),
    (101, "После обновления Google Chrome до версии 124.0.6367.91 перестал работать вход через корпоративную учётную запись.", "Google Chrome", "124.0.6367.91"),
    (102, "В PostgreSQL 16.4 перестало выполняться автоматическое создание резервных копий.", "PostgreSQL", "16.4"),
    (103, "Microsoft Office 2019 перестал активироваться после переустановки Windows 11.", "Microsoft Office;Windows", "2019;11"),
    (104, "В Windows Server 2019 возникла проблема с подключением сетевых папок.", "Windows Server 2019", ""),
    (105, "Microsoft Excel версии 2403 не позволяет сохранить книгу после изменения формул.", "Microsoft Excel", "2403"),
    (106, "После обновления Mozilla Firefox до версии 126.0 перестали загружаться PDF-документы.", "Mozilla Firefox", "126.0"),
    (107, "В Python 3.12.4 перестала работать установка пакетов через pip. При этом код ошибки — 404.", "Python", "3.12.4"),
    (108, "В Visual Studio Code версии 1.89.1 перестал работать встроенный отладчик.", "Visual Studio Code", "1.89.1"),
    (109, "В Windows 11 после установки обновления KB5037853 пропал звук.", "Windows", "11"),
    (110, "Microsoft Outlook и Microsoft Word перестали запускаться после обновления Microsoft Office 2021.", "Microsoft Outlook;Microsoft Word;Microsoft Office", "2021"),
    (111, "В Google Chrome версии 125.0.6422.60 и Mozilla Firefox версии 127.0 не работает авторизация.", "Google Chrome;Mozilla Firefox", "125.0.6422.60;127.0"),
    (112, "В Windows 10 при запуске приложения появляется ошибка 2024. Проблема не связана с обновлением системы.", "Windows", "10"),
    (113, "Microsoft PowerPoint версии 16.0.17425.20176 закрывается при открытии презентаций.", "Microsoft PowerPoint", "16.0.17425.20176"),
    (114, "После обновления PostgreSQL с версии 14.10 до 16.4 перестал запускаться сервер баз данных.", "PostgreSQL", "14.10;16.4"),
    (115, "В Windows Server 2022 и PostgreSQL 16.4 возникли проблемы с подключением к базе данных.", "Windows Server 2022;PostgreSQL", "16.4"),
    (116, "Microsoft Office 365 и Microsoft Excel не открывают файлы формата XLSX.", "Microsoft Office 365;Microsoft Excel", ""),
    (117, "В Opera версии 107.0.5045.36 после обновления перестали работать уведомления.", "Opera", "107.0.5045.36"),
    (118, "В Adobe Photoshop 25.3 и Microsoft Excel 16.0 возникают ошибки при экспорте данных.", "Adobe Photoshop;Microsoft Excel", "25.3;16.0"),
    (119, "В Windows 11 обнаружена ошибка 0x0000007B. После перезагрузки система работает нормально.", "Windows", "11"),
    (120, "После установки Microsoft Office 2021 и Windows Server 2022 перестал работать корпоративный документооборот.", "Microsoft Office;Windows Server 2022", "2021"),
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
            f"Повторяющиеся ID: {sorted(duplicates)}. "
            "Добавление отменено."
        )

    result = pd.concat([df, new_df], ignore_index=True)

    result.to_csv(
        DATA_PATH,
        index=False,
        encoding="utf-8-sig"
    )

    print("Четвёртая партия успешно добавлена!")
    print("Всего обращений:", len(result))
    print("Добавлено новых обращений:", len(new_df))


if __name__ == "__main__":
    main()
