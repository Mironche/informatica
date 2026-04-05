# TODO решите задачу
import json

def task() -> float:
    # Чтение JSON файла
    with open('data.json', 'r', encoding='utf-8') as file:
        data = json.load(file)

    # Вычисление суммы произведений
    total = sum(item['score'] * item['weight'] for item in data)

    # Возврат с округлением до 3 знаков
    return round(total, 3)


# Вывод результата
print(task())
