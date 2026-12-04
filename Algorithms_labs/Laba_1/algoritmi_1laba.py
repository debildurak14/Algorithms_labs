import random
import time
import math

# 1)Линейный:
def linear_search(products, target):
    for i in range(len(products)):
        if products[i]["id"] == target:
            return i
    return -1

# 2)Бинарный:
def binary_search(products, target):
    left = 0
    right = len(products) - 1

    while left <= right:
        middle = (left + right) // 2

        if products[middle]["id"] == target:
            return middle
        if products[middle]["id"] < target:
            left = middle + 1
        else:
            right = middle - 1
    return -1

# 3)Прыжковый:
def jump_search(products, target):
    n = len(products)
    step = int(math.sqrt(n))
    left = 0
    right = step

    while left < n and products[min(right, n) - 1]["id"] < target:
        left = right
        right += step

        if left >= n:
            return -1

    while left < min(right, n):
        if products[left]["id"] == target:
            return left
        left += 1
    return -1

# 4)Экспоненциальный:
def exponential_search(products, target):
    n = len(products)

    if products[0]["id"] == target:
        return 0

    index = 1

    while index < n and products[index]["id"] <= target:
        index *= 2

    left = index // 2
    right = min(index, n - 1)

    # Бинарный поиск внутри найденного диапазона
    while left <= right:
        middle = (left + right) // 2

        if products[middle]["id"] == target:
            return middle

        if products[middle]["id"] < target:
            left = middle + 1
        else:
            right = middle - 1
    return -1


# СОЗДАНИЕ ТОВАРОВ
print("Создание 1 000 000 товаров...")

products = []

for i in range(1, 1_000_001):
    products.append({
        "id": i,
        "name": "Товар " + str(i)
    })

print("Товары созданы.")

# Перемешиваем и сортируем по id
random.shuffle(products)

products.sort(key=lambda x: x["id"])
print("Товары отсортированы.\n")


# ТОВАРЫ ДЛЯ ПОИСКА
random_id = random.randint(1, 1_000_000)
targets = [
    1,
    500_000,
    1_000_000,
    random_id,
    1_000_001
]

target_names = [
    "1",
    "500 000",
    "1 000 000",
    "Случайный",
    "Отсутствующий"
]

# ПРОВЕРКА АЛГОРИТМОВ
algorithms = [
    ("Линейный", linear_search),
    ("Бинарный", binary_search),
    ("Прыжковый", jump_search),
    ("Экспоненциальный", exponential_search)
]

results = []


for name, algorithm in algorithms:
    times = []
    print(name + " поиск:")

    for target in targets:
        start = time.perf_counter()
        result = algorithm(products, target)
        end = time.perf_counter()
        search_time = end - start
        times.append(search_time)

        if result != -1:
            print("  " + str(target) + " - найден")
        else:
            print("  " + str(target) + "- не найден")

    total_time = sum(times)
    average_time = total_time / 5

    results.append((name, times, total_time, average_time))
    print()


# ИТОГОВАЯ ТАБЛИЦА
print("=" * 125)
print("ИТОГОВАЯ ТАБЛИЦА")
print("=" * 125)

print(
    f"{'Алгоритм':<18}"
    f"{'1':<15}"
    f"{'500 000':<15}"
    f"{'1 000 000':<15}"
    f"{'Случайный':<15}"
    f"{'Отсутствующий':<17}"
    f"{'Общее время':<15}" 
    f"{'Среднее время':<15}"
)
print("-" * 125)
for name, times, total, average in results:
    print(
        f"{name:<18}"
        f"{times[0]:<15.8f}"
        f"{times[1]:<15.8f}"
        f"{times[2]:<15.8f}"
        f"{times[3]:<15.8f}"
        f"{times[4]:<17.8f}"
        f"{total:<15.8f}"
        f"{average:<15.8f}"
    )
print("=" * 125)
print("Время указано в секундах.")