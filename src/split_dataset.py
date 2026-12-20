import json
from pathlib import Path
from sklearn.model_selection import train_test_split


def split_dataset():
    # Загружаем весь датасет
    with open("data/generated_tickets.json", "r", encoding="utf-8") as file:
        tickets = json.load(file)

    # Сначала выделяем 80% для обучения
    train_data, temp_data = train_test_split(
        tickets,
        test_size=0.2,
        random_state=42,
        shuffle=True
    )

    # Оставшиеся 20% делим поровну
    val_data, test_data = train_test_split(
        temp_data,
        test_size=0.5,
        random_state=42,
        shuffle=True
    )

    # Создаём папку для готовых выборок
    output_dir = Path("data/processed")
    output_dir.mkdir(parents=True, exist_ok=True)

    # Сохраняем три набора данных
    datasets = {
        "train.json": train_data,
        "validation.json": val_data,
        "test.json": test_data
    }

    for filename, data in datasets.items():
        with open(output_dir / filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

        print(f"{filename}: {len(data)} обращений")

    print("\nРазделение датасета завершено!")


if __name__ == "__main__":
    split_dataset()