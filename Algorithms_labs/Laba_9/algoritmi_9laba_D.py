# 9 Лабораторная D. Расстановка минимального количества вышек связи

cities = list(map(int, input("Введите координаты городов: ").split()))
radius = int(input("Введите радиус покрытия вышки: "))

cities.sort()  # Сортируем координаты городов

towers = []
i = 0

while i < len(cities):
    # Берём самый левый непокрытый город
    left = cities[i]

    # Находим самый правый город,
    # в пределах радиуса от left
    j = i
    while j < len(cities) and cities[j] <= left + radius:
        j += 1

    # Размещаем вышку на последнем найденном городе
    tower = cities[j - 1]
    towers.append(tower)

    # Пропускаем города, покрытые вышкой
    while i < len(cities) and cities[i] <= tower + radius:
        i += 1

print("Количество вышек:", len(towers))
print("Позиции вышек:", towers)

# Пример:
# Координаты городов: 1 2 3 4 5 6 7 8 9 10
# Радиус покрытия вышки: 2