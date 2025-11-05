def find_optimal_combination(remaining_capacity, cur_index):
    # Базовый случай: все предметы рассмотрены
    if cur_index == len(new_items):
        return (0, [])
        
    # Проверяем мемоизацию
    cache_key = (remaining_capacity, cur_index)
    if cache_key in memoization_cache:
        return memoization_cache[cache_key]
        
    cur_item = new_items[cur_index]
        
    # Если не берём предмет
    points_without_item, items_list_without = find_optimal_combination(remaining_capacity,cur_index + 1)
    points_without_item -= cur_item["value"]
        
    # Если берём предмет
    points_with_item = 0
    items_list_with = []
    if cur_item["size"] <= remaining_capacity:
        points_from_remaining, items_from_remaining = find_optimal_combination(remaining_capacity - cur_item["size"], cur_index + 1)
        points_with_item = points_from_remaining + cur_item["value"]
        items_list_with = [cur_item["stuff"]] + items_from_remaining
        
    # Выбираем лучший вариант
    if points_with_item > points_without_item:
        best_result = (points_with_item, items_list_with)
    else:
        best_result = (points_without_item, items_list_without)
        
    memoization_cache[cache_key] = best_result
    return best_result


def solution(backpack_size, starting_points):
    backpack_size = backpack_size - find_size(REQUIRED_ITEM)
    points_from_items, selected_items = find_optimal_combination(backpack_size, 0)
    total_points = starting_points + points_from_items + find_value(REQUIRED_ITEM)
    selected_items += REQUIRED_ITEM
    return total_points, selected_items


def find_size(item):
    for it in ITEMS:
        if it["stuff"] == item:
            return it["size"]


def find_value(item):
    for it in ITEMS:
        if it["stuff"] == item:
            return it["value"]
    

def show_result(points, stuff, x , y):
    # Создаем рюкзак 2x4
    backpack = [["[ ]"] * x for i in range(y)]
    
    # Заполняем предметами
    pos = 0
    for item in stuff:
        size = find_size(item)
        for i in range(size):
            row = pos // x
            col = pos % x
            backpack[row][col] = f"[{item}]"
            pos += 1

    # Выводим результат
    res = ""
    for row in backpack:
        res += (" ".join(row)) + "\n"
    res += f"{"Итого очков: "}{points}"
    return res


ITEMS = [
        {"stuff":"r", "size": 3, "value": 25},
        {"stuff": "p", "size": 2, "value": 15},
        {"stuff": "a", "size": 2, "value": 15},
        {"stuff": "m", "size": 2, "value": 20},
        {"stuff": "i", "size": 1, "value": 5},
        {"stuff": "k", "size": 1, "value": 15},
        {"stuff": "x", "size": 3, "value": 20},
        {"stuff": "t", "size": 1, "value": 25},
        {"stuff": "f", "size": 1, "value": 15},
        {"stuff": "d", "size": 1, "value": 10},
        {"stuff": "s", "size": 2, "value": 20},
        {"stuff": "c", "size": 2, "value": 20}
    ]
X = 4  # длина рюкзака
Y = 2  # ширина рюкзака
BACKPACK_SIZE = X * Y   # 4x2 = 8
STARTING_POINTS = 10
REQUIRED_ITEM = "d"     # заражение
new_items = [item for item in ITEMS if item["stuff"] != REQUIRED_ITEM]
memoization_cache = {}
points, items = solution(BACKPACK_SIZE, STARTING_POINTS)
res = show_result(points, items, X ,Y)
print(res)
