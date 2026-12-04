"""
Двоичная куча (Max-Heap) - структура данных, в
которой каждый родитель больше или равен своим детям.
Она хранится в списке, а добавление и удаление максимума
поддерживают свойства кучи.
"""
# В этой куче максимальный элемент всегда
# находится в корне (первом элементе списка).

# Создаём пустую кучу
class MaxHeap:
    def __init__(self):
        self.heap = []

    # Добавляем элемент в конец
    def add(self, value):
        self.heap.append(value)
        i = len(self.heap) - 1

        # Поднимаем его вверх, если он больше родителя
        while i > 0:
            parent = (i - 1) // 2

            # Меняем местами элемент и родителя
            if self.heap[i] > self.heap[parent]:
                self.heap[i], self.heap[parent] = self.heap[parent], self.heap[i]
                i = parent
            else:
                break

    def find_max(self):  # Максимум
        if self.heap:
            return self.heap[0]
        return None

    def find_min(self):  # Минимум
        if self.heap:
            return min(self.heap)
        return None

    # Запоминаем удаляемый элемент
    def remove_index(self, i):
        removed = self.heap[i]

        # Заменяем его последним элементом списка
        self.heap[i] = self.heap[-1]
        self.heap.pop()

        # Восстанавливаем свойства кучи
        if i < len(self.heap):
            self.sift_down(i)
            self.sift_up(i)

        return removed

    # Опускаем элемент вниз, если он меньше своих детей
    def sift_down(self, i):
        while True:
            left = 2 * i + 1
            right = 2 * i + 2
            largest = i

            # Проверка детей ;D
            if left < len(self.heap) and self.heap[left] > self.heap[largest]:
                largest = left

            if right < len(self.heap) and self.heap[right] > self.heap[largest]:
                largest = right

            if largest == i:
                break

            # Меняем элемент с большим ребёнком
            self.heap[i], self.heap[largest] = self.heap[largest], self.heap[i]
            i = largest

    # Поднимаем элемент, если он больше родителя
    def sift_up(self, i):
        while i > 0:
            parent = (i - 1) // 2

            if self.heap[i] > self.heap[parent]:
                self.heap[i], self.heap[parent] = self.heap[parent], self.heap[i]
                i = parent
            else:
                break

    # Удаляем корень, если куча не пустая
    def remove_max(self):
        if not self.heap:
            return None
        return self.remove_index(0)

    # Находим индекс минимального элемента
    def remove_min(self):
        if not self.heap:
            return None
        i = self.heap.index(min(self.heap))

        return self.remove_index(i)

    def merge(self, other):  # Слияние куч
        for value in other:
            self.add(value)

 # ВИЗУАЛИЗАЦИЯ КУЧИ В ВИДЕ ДЕРЕВА
    def print_tree(self, i=0, prefix="", is_left=True):
        if i >= len(self.heap):
            return

        # Сначала выводим правого потомка
        right = 2 * i + 2
        left = 2 * i + 1

        if right < len(self.heap):
            self.print_tree(right, prefix + ("│   " if is_left else "    "), False)

        # Выводим текущий узел
        print(prefix + ("└── " if is_left else "┌── ") + str(self.heap[i]))

        # Затем выводим левого потомка
        if left < len(self.heap):
            self.print_tree(left, prefix + ("    " if is_left else "│   "), True)


# Меню
h = MaxHeap()

while True:
    print("\n1 - Добавить элемент")
    print("2 - Найти максимум")
    print("3 - Найти минимум")
    print("4 - Удалить максимум")
    print("5 - Удалить минимум")
    print("6 - Слияние с другой кучей")
    print("7 - Показать дерево")
    print("0 - Выход")

    choice = input("Выберите действие: ")

    if choice == "1":
        h.add(int(input("Введите число: ")))

    elif choice == "2":
        print("Максимум:", h.find_max())

    elif choice == "3":
        print("Минимум:", h.find_min())

    elif choice == "4":
        print("Удалено:", h.remove_max())

    elif choice == "5":
        print("Удалено:", h.remove_min())

    elif choice == "6":
        other = list(map(int, input("Введите элементы второй кучи: ").split()))
        h.merge(other)
        print("Кучи объединены")

    elif choice == "7":
        print("Дерево кучи:")
        h.print_tree()

    elif choice == "0":
        break

    else:
        print("Неверный выбор")