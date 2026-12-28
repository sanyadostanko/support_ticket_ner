
from pathlib import Path
import pandas as pd

DATA_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "manual_tickets.csv"
)

tickets = [
    (121, "После обновления Microsoft Outlook 2405 перестала работать синхронизация почтовых сообщений.", "Microsoft Outlook", "2405"),
    (122, "В Microsoft PowerPoint версии 16.0.17531.20120 не воспроизводится звук в презентациях.", "Microsoft PowerPoint", "16.0.17531.20120"),
    (123, "Microsoft Office 365 перестал сохранять изменения в документах после выхода из учётной записи.", "Microsoft Office 365", ""),
    (124, "На сервере с Windows Server 2022 не запускается служба печати после установки обновлений.", "Windows Server 2022", ""),
    (125, "В Microsoft Outlook версии 2406 при отправке письма появляется сообщение об ошибке.", "Microsoft Outlook", "2406"),
    (126, "Microsoft PowerPoint 2021 закрывается при попытке открыть презентацию с большим количеством изображений.", "Microsoft PowerPoint", "2021"),
    (127, "После обновления Windows Server 2019 до версии 1809 перестали подключаться сетевые диски.", "Windows Server 2019", "1809"),
    (128, "В Microsoft Office 365 не работает автоматическое сохранение файлов Excel.", "Microsoft Office 365", ""),
    (129, "Microsoft Outlook и Microsoft Exchange не синхронизируют календарь. Проблема появилась после обновления почтового клиента.", "Microsoft Outlook", ""),
    (130, "В Microsoft PowerPoint версии 2402 перестала работать функция демонстрации экрана.", "Microsoft PowerPoint", "2402"),
    (131, "После обновления Windows Server 2022 до сборки 20348.2402 перестала запускаться служба IIS.", "Windows Server 2022", "20348.2402"),
    (132, "В Microsoft Outlook 2019 не отображаются вложения в полученных письмах.", "Microsoft Outlook", "2019"),
    (133, "Microsoft Office 365 и Microsoft PowerPoint не открывают презентации формата PPTX.", "Microsoft Office 365;Microsoft PowerPoint", ""),
    (134, "В Windows Server 2016 после установки обновления KB5030213 перестала работать служба удалённого доступа.", "Windows Server 2016", ""),
    (135, "Microsoft Outlook версии 16.0.17531.20120 неожиданно завершает работу при поиске писем.", "Microsoft Outlook", "16.0.17531.20120"),
    (136, "После установки Microsoft PowerPoint 2024 перестали отображаться шрифты в презентациях.", "Microsoft PowerPoint", "2024"),
    (137, "В Microsoft Office 365 при открытии документов Word появляется ошибка 0x80070005.", "Microsoft Office 365", ""),
    (138, "Windows Server 2022 и PostgreSQL 16.5 перестали взаимодействовать после изменения сетевых настроек.", "Windows Server 2022;PostgreSQL", "16.5"),
    (139, "В Microsoft Outlook версии 2407 не работает поиск по архиву сообщений.", "Microsoft Outlook", "2407"),
    (140, "Microsoft PowerPoint 2019 не позволяет экспортировать презентацию в видеофайл.", "Microsoft PowerPoint", "2019"),
    (141, "На сервере установлены Windows Server 2019 и Windows Server 2022. После обновления возникли проблемы с доступом.", "Windows Server 2019;Windows Server 2022", ""),
    (142, "В Microsoft Office 365 перестала работать проверка орфографии в Microsoft Word.", "Microsoft Office 365;Microsoft Word", ""),
    (143, "После обновления Microsoft Outlook до версии 2410 письма стали попадать в папку нежелательной почты.", "Microsoft Outlook", "2410"),
    (144, "В Microsoft PowerPoint версии 16.0.17628.20144 не удаётся вставить видео в слайды.", "Microsoft PowerPoint", "16.0.17628.20144"),
    (145, "Windows Server 2022 перестал обнаруживать сетевой принтер. В журнале событий указано 15 предупреждений.", "Windows Server 2022", ""),
    (146, "Microsoft Outlook 2021 и Microsoft Word 2021 не запускаются после установки обновлений Office.", "Microsoft Outlook;Microsoft Word", "2021"),
    (147, "В Microsoft Office 365 возникла ошибка при сохранении файла размером 250 МБ.", "Microsoft Office 365", ""),
    (148, "После обновления Windows Server 2019 до сборки 17763.5936 перестал работать удалённый рабочий стол.", "Windows Server 2019", "17763.5936"),
    (149, "В Microsoft PowerPoint версии 2501 перестали открываться старые презентации.", "Microsoft PowerPoint", "2501"),
    (150, "Microsoft Outlook и Microsoft Office 365 не позволяют отправлять письма с вложениями.", "Microsoft Outlook;Microsoft Office 365", ""),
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

    print("Пятая партия успешно добавлена!")
    print("Всего обращений:", len(result))
    print("Добавлено новых обращений:", len(new_df))


if __name__ == "__main__":
    main()
