
import json


def load_texts(filename):
    with open(filename, "r", encoding="utf-8") as file:
        tickets = json.load(file)

    return {
        ticket["text"].strip().lower()
        for ticket in tickets
    }


train = load_texts("data/processed/train.json")
validation = load_texts("data/processed/validation.json")
test = load_texts("data/processed/test.json")

print("ПРОВЕРКА РАЗДЕЛЕНИЯ ДАННЫХ")
print("-" * 40)

print("Совпадения train и validation:", len(train & validation))
print("Совпадения train и test:", len(train & test))
print("Совпадения validation и test:", len(validation & test))

if not (train & validation or train & test or validation & test):
    print("\nПроверка пройдена! Пересечений нет.")
else:
    print("\nОбнаружены повторяющиеся обращения!")
