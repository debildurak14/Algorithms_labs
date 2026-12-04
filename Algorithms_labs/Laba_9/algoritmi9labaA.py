# Задание A. Выбор активностей

activities = [
    (1, 4), (3, 5), (0, 6), (5, 7),
    (3, 8), (5, 9), (6, 10), (8, 11),
    (8, 12), (2, 13), (12, 14)
]

# Сортируем активности по времени окончания
activities.sort(key=lambda x: x[1])

selected = []
last_end = 0

# Выбираем непересекающиеся активности
for start, end in activities:
    if start >= last_end:
        selected.append((start, end))
        last_end = end

print("Выбранные активности:", selected)
print("Количество активностей:", len(selected))

# В ответе максимальное количество активностей, которые можно выполнить без пересечений.