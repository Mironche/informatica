
# Простая функция для поиска индекса товара в списке
def find_index(items, target):
    # Проходим по всем индексам списка
    for i in range(len(items)):
        # Если нашли нужный товар, то возвращаем его индекс
        if items[i] == target:
            return i
        #сли отсутствует товар, то none
    return None

items_list = ['яблоко', 'банан', 'апельсин', 'груша', 'киви', 'банан']
# Проверяем несколько товаров
for find_item in ['банан', 'груша', 'персик']:
    index_item = find_index(items_list, find_item)  # вызываем нашу функцию
    if index_item is not None:
        print(f"Первое вхождение товара '{find_item}' имеет индекс {index_item}")
    else:
        print(f"Товар '{find_item}' не найден в списке.")