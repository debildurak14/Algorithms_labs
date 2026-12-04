# Задание C. Соединение кабелей

import heapq

cables = [4, 3, 2, 6]

# Создаём минимальную кучу
heapq.heapify(cables)

total_cost = 0

# Соединяем два самых коротких кабеля
while len(cables) > 1:
    first = heapq.heappop(cables)
    second = heapq.heappop(cables)

    cost = first + second
    total_cost += cost  # Повторяем пока не останется один кабель

    heapq.heappush(cables, cost)

    print("Соединяем:", first, "+", second, "=", cost)

print("Минимальная общая стоимость:", total_cost)