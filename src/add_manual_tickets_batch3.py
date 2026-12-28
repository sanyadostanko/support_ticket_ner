
from pathlib import Path
import pandas as pd

DATA_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "manual_tickets.csv"
)

tickets = [
    (61, "После обновления Microsoft Word до версии 16.0.17425 перестали работать макросы.", "Microsoft Word", "16.0.17425"),
    (62, "В Google Chrome не загружаются файлы. Используется Google Chrome версии 122.0.6261.95.", "Google Chrome", "122.0.6261.95"),
    (63, "На компьютере установлены Windows 11 и Microsoft Office 2021. После обновления перестали открываться документы.", "Windows;Microsoft Office", "11;2021"),
    (64, "В PostgreSQL 16.3 не выполняется резервное копирование базы данных.", "PostgreSQL", "16.3"),
    (65, "Adobe Photoshop перестал сохранять изображения в формате PNG после обновления до версии 25.2.", "Adobe Photoshop", "25.2"),
    (66, "После установки Python 3.12.3 программа сообщает об ошибке 404 при обращении к серверу.", "Python", "3.12.3"),
    (67, "В Visual Studio Code версии 1.88.0 перестало работать автодополнение кода.", "Visual Studio Code", "1.88.0"),
    (68, "Mozilla Firefox и Opera не открывают корпоративный сайт. В журнале браузера указан код ошибки 502.", "Mozilla Firefox;Opera", ""),
    (69, "В Microsoft Excel версии 16.0.17531.20120 формулы возвращают неправильные значения.", "Microsoft Excel", "16.0.17531.20120"),
    (70, "После обновления Windows 10 до сборки 19045.4291 перестал работать Bluetooth.", "Windows", "10;19045.4291"),
    (71, "В PostgreSQL 15.8 и PostgreSQL 16.3 обнаружено различие в обработке запросов.", "PostgreSQL", "15.8;16.3"),
    (72, "После обновления Microsoft Office перестали запускаться офисные приложения.", "Microsoft Office", ""),
    (73, "В Google Chrome версии 123.0.6312.86 перестали работать уведомления с веб-сайтов.", "Google Chrome", "123.0.6312.86"),
    (74, "В Adobe Photoshop и Lightroom возникают ошибки при обработке фотографий.", "Adobe Photoshop", ""),
    (75, "На сервере установлена Windows Server 2022. После обновления перестали запускаться службы.", "Windows Server 2022", ""),
    (76, "В Python 3.11.8 не удаётся установить пакет через pip. Ошибка установки имеет код 1.", "Python", "3.11.8"),
    (77, "После обновления Microsoft Word 2019 перестал корректно отображаться текст в документах.", "Microsoft Word", "2019"),
    (78, "В браузере Opera версии 106.0.4998.70 не работает воспроизведение аудио.", "Opera", "106.0.4998.70"),
    (79, "Visual Studio Code и Python установлены на компьютере, но редактор не видит интерпретатор версии 3.12.1.", "Visual Studio Code;Python", "3.12.1"),
    (80, "В 7-Zip не открывается архив с 25 файлами. Размер архива составляет 120 МБ.", "7-Zip", ""),
    (81, "После обновления Windows 11 и Google Chrome до версии 124.0.6367.60 перестал работать корпоративный портал.", "Windows;Google Chrome", "11;124.0.6367.60"),
    (82, "В PostgreSQL отсутствует доступ к таблице с именем version_15.6. Проблема возникла после изменения прав.", "PostgreSQL", ""),
    (83, "Microsoft Excel версии 16.0.17628 перестал открывать файлы большого размера.", "Microsoft Excel", "16.0.17628"),
    (84, "В Mozilla Firefox 125.0 и Google Chrome 124.0.6367.60 некорректно отображаются шрифты.", "Mozilla Firefox;Google Chrome", "125.0;124.0.6367.60"),
    (85, "После установки Adobe Photoshop 2024 программа не видит графический планшет.", "Adobe Photoshop", "2024"),
    (86, "После запуска Windows 10 возникает ошибка с кодом 120.", "Windows", "10"),
    (87, "В Python версии 3.10.12 и Python версии 3.11.8 наблюдается разное поведение программы.", "Python", "3.10.12;3.11.8"),
    (88, "В Microsoft Excel перестала работать сортировка данных. В таблице содержится 5000 строк.", "Microsoft Excel", ""),
    (89, "После обновления PostgreSQL до версии 17.0 перестало работать подключение старого приложения.", "PostgreSQL", "17.0"),
    (90, "В Microsoft Office 365 и Windows 11 возникли проблемы с активацией офисных приложений.", "Microsoft Office 365;Windows", "11"),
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

    print("Третья партия успешно добавлена!")
    print("Всего обращений:", len(result))
    print("Добавлено новых обращений:", len(new_df))


if __name__ == "__main__":
    main()
