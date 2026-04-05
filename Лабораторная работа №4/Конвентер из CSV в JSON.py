# TODO импортировать необходимые модули
import csv
import json

INPUT_FILENAME = "input.csv"
OUTPUT_FILENAME = "output.json"

def task() -> None:
    # TODO считать содержимое csv файла
    with open(INPUT_FILENAME, 'r', encoding='utf-8') as csv_file:
        # Используем DictReader для чтения CSV с заголовками
        reader = csv.DictReader(csv_file)

        # Преобразуем каждую строку в словарь и собираем в список
        data = []
        for row in reader:
            data.append(dict(row))

    # TODO Сериализовать в файл с отступами равными 4
    with open(OUTPUT_FILENAME, 'w', encoding='utf-8') as json_file:
        json.dump(data, json_file, ensure_ascii=False, indent=4)

if __name__ == '__main__':
    task()
    with open(OUTPUT_FILENAME) as output_f:
        for line in output_f:
            print(line, end="")



