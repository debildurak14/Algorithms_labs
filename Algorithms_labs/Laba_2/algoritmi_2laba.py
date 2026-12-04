import random
import time

# 1. Создание товаров
print("Создание 1 000 000 товаров...")

products = []
for i in range(1, 1_000_001):
    products.append({
        "id": random.randint(1, 10_000_000),
        "name": "Товар " + str(i)
    })
print("Товары созданы.\n")

# 2. Сортировка выбором
def selection_sort(array):

    for i in range(len(array)):
        min_index = i
        for j in range(i + 1, len(array)):

            if array[j]["id"] < array[min_index]["id"]:
                min_index = j
        array[i], array[min_index] = array[min_index], array[i]
    return array

# 3. Сортировка вставками
def insertion_sort(array):

    for i in range(1, len(array)):
        current = array[i]
        j = i - 1
        while j >= 0 and array[j]["id"] > current["id"]:
            array[j + 1] = array[j]
            j -= 1
        array[j + 1] = current
    return array

# 4. Быстрая сортировка
def quick_sort(array):

    if len(array) <= 1:
        return array
    pivot = array[len(array) // 2]["id"]
    left = []
    middle = []
    right = []
    for product in array:
        if product["id"] < pivot:
            left.append(product)
        elif product["id"] == pivot:
            middle.append(product)
        else:
            right.append(product)
    return quick_sort(left) + middle + quick_sort(right)

# 5. Проверка сортировок
print("Проверка алгоритмов сортировки...")
print("Для медленных сортировок используется 10 000 товаров.\n")

# (Берём 10 000 товаров):
test_products = products[:10_000]

array = test_products.copy()
start = time.perf_counter()
selection_sort(array)
end = time.perf_counter()
selection_time = end - start
print("Сортировка выбором:", selection_time, "сек.")

array = test_products.copy()
start = time.perf_counter()
insertion_sort(array)
end = time.perf_counter()
insertion_time = end - start
print("Сортировка вставками:", insertion_time, "сек.")

array = test_products.copy()
start = time.perf_counter()
array = quick_sort(array)
end = time.perf_counter()
quick_time = end - start
print("Быстрая сортировка:", quick_time, "сек.\n")

# 6. COUNTING SORT (Сортировка подсчётом) (4 задание)
print("=" * 80)
print("COUNTING SORT — HTTP-СТАТУСЫ")
print("=" * 80)

# (Создаём 10 000 HTTP-ответов):
statuses = []
possible_statuses = [200, 201, 400, 401, 403, 404, 500, 502, 503]
for i in range(10_000):
    statuses.append(random.choice(possible_statuses))

def counting_sort(array):
    max_status_value = max(array)
    count = [0] * (max_status_value + 1) # Создаём массив счётчиков

    # Кол-во каждого значения:
    for number in array:
        count[number] += 1

    result = []
    for number in range(len(count)):
        for i in range(count[number]):
            result.append(number)
    return result

start = time.perf_counter()
sorted_statuses = counting_sort(statuses)
end = time.perf_counter()
counting_time = end - start

print("HTTP-статусы отсортированы.")
print("Время Counting Sort:", counting_time, "сек.")
print("Первые 20 результатов:")
print(sorted_statuses[:20])
print()

# 7. RADIX SORT по разрядам (Сортировка IPv4-адресов)
print("=" * 80)
print("RADIX SORT — IP-АДРЕСА")
print("=" * 80)

# Создаём случайный IPv4:
def create_ip():
    return (
        str(random.randint(0, 255)) + "." +
        str(random.randint(0, 255)) + "." +
        str(random.randint(0, 255)) + "." +
        str(random.randint(0, 255))
    )

# Преобразуем IP в число:
def ip_to_number(ip):
    parts = ip.split(".")
    return (
        int(parts[0]) * 256 ** 3 +
        int(parts[1]) * 256 ** 2 +
        int(parts[2]) * 256 +
        int(parts[3])
    )

def radix_sort(array):
    numbers = []
    for ip in array:
        numbers.append(ip_to_number(ip))

    max_number = max(numbers) # Макс.число
    position = 1
    while max_number // position > 0:
        count = [0] * 10

        # Подсчёт цифр:
        for number in numbers:
            digit = (number // position) % 10
            count[digit] += 1

        for i in range(1, 10):
            count[i] += count[i - 1]
        result = [0] * len(numbers)

        # Сортировка по текущему разряду
        for i in range(len(numbers) - 1, -1, -1):
            digit = (numbers[i] // position) % 10
            result[count[digit] - 1] = numbers[i]
            count[digit] -= 1
        numbers = result
        position *= 10

    # Возвращаем IP обратно:
    sorted_ips = []
    for number in numbers:
        a = number // (256 ** 3)
        b = (number // (256 ** 2)) % 256
        c = (number // 256) % 256
        d = number % 256
        sorted_ips.append(
            str(a) + "." +
            str(b) + "." +
            str(c) + "." +
            str(d)
        )
    return sorted_ips

# Создаём IP-адреса:
ips = []
for i in range(10_000):
    ips.append(create_ip())

start = time.perf_counter()
sorted_ips = radix_sort(ips)
end = time.perf_counter()
radix_time = end - start

print("IP-адреса отсортированы.")
print("Время Radix Sort:", radix_time, "сек.")
print("Первые 10 IP:")
print(sorted_ips[:10])
print()

# 8. ИТОГОВАЯ ТАБЛИЦА
print("=" * 80)
print("ИТОГОВАЯ ТАБЛИЦА")
print("=" * 80)
print(f"{'Алгоритм':<25} {'Количество':<15} {'Время, сек.':<15}")
print("-" * 80)
print(f"{'Сортировка выбором':<25} {'10 000':<15} {selection_time:<15.6f}")
print(f"{'Сортировка вставками':<25} {'10 000':<15} {insertion_time:<15.6f}")
print(f"{'Быстрая сортировка':<25} {'10 000':<15} {quick_time:<15.6f}")
print(f"{'Counting Sort':<25} {'10 000':<15} {counting_time:<15.6f}")
print(f"{'Radix Sort':<25} {'10 000':<15} {radix_time:<15.6f}")
print("=" * 80)

# 9. ВЫВОД
print("\nВЫВОД:")
print("Сортировка выбором и сортировка вставками")
print("работают медленнее на больших объёмах данных.")
print("\nБыстрая сортировка работает значительно быстрее")
print("на большом количестве обычных данных.")
print("\nCounting Sort хорошо подходит для HTTP-статусов,")
print("так как диапазон значений ограничен.")
print("\nRadix Sort подходит для IPv4-адресов,")
print("так как IP можно сортировать по разрядам.")