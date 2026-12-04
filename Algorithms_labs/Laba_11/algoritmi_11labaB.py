"""
Левосторонняя куча (Min-Heap) - дерево, в
котором минимальный элемент находится в корне.
Её главная особенность - эффективное слияние двух
куч с помощью рекурсивной функции merge().
Основное преимущество левосторонней кучи - возможность
быстро объединять две кучи с помощью рекурсивной операции слияния.
"""
# В этой куче минимальный элемент всегда
# находится в корне дерева.

# Создание узла
class Node:
    def __init__(self, value):
        self.value = value

        # Левый и правый потомки
        self.left = None
        self.right = None

        self.npl = 0  # NPL - длина кратчайшего пути до отсутствующего узла

# Если одна куча пустая, возвращаем другую
def merge(a, b):
    if a is None:
        return b
    if b is None:
        return a

    # Меньший элемент должен быть корнем
    if a.value > b.value:
        a, b = b, a

    a.right = merge(a.right, b)  # Объединяем правое поддерево с другой кучей

    # Проверяем левостороннее свойство:
    # Если левый NPL меньше правого, меняем поддеревья
    if a.left is None or (a.left.npl < a.right.npl):
        a.left, a.right = a.right, a.left

    # Пересчитываем NPL
    if a.right is None:
        a.npl = 0
    else:
        a.npl = a.right.npl + 1
    return a  # Возвращаем корень объединённой кучи


# Создаём новый узел и объединяем его с кучей
def add(root, value):
    return merge(root, Node(value))

# Минимальный элемент находится в корне
def find_min(root):
    if root is None:
        return None
    return root.value

# Собираем все значения дерева в список
def get_values(root):
    if root is None:
        return []
    return [root.value] + get_values(root.left) + get_values(root.right)

# Ищем максимальный элемент среди всех узлов
def find_max(root):
    values = get_values(root)

    if values:
        return max(values)
    return None

# Удаление минимального элемента (корня)
def remove_min(root):
    if root is None:
        return None, None

    value = root.value

    # Объединяем два поддерева вместо удалённого корня
    root = merge(root.left, root.right)

    return root, value


# Получаем все элементы дерева
def remove_max(root):
    values = get_values(root)

    if not values:
        return root, None

    value = max(values)
    values.remove(value)

    # Заново собираем кучу из оставшихся элементов
    root = None
    for x in values:
        root = add(root, x)

    return root, value


# ВИЗУАЛИЗАЦИЯ ЛЕВОСТОРОННЕЙ КУЧИ
def print_tree(root, prefix="", is_left=True):
    if root is None:
        return

    # Сначала отображаем правое поддерево
    if root.right:
        print_tree(root.right, prefix + ("│   " if is_left else "    "), False)

    # Выводим значение узла и его NPL
    print(prefix + ("└── " if is_left else "┌── ") +
          str(root.value) + " (NPL=" + str(root.npl) + ")")

    # Затем отображаем левое поддерево
    if root.left:
        print_tree(root.left, prefix + ("    " if is_left else "│   "), True)


# Меню
root = None

while True:
    print("\n1 - Добавить элемент")
    print("2 - Найти минимум")
    print("3 - Найти максимум")
    print("4 - Удалить минимум")
    print("5 - Удалить максимум")
    print("6 - Слияние с другой кучей")
    print("7 - Показать дерево")
    print("0 - Выход")

    choice = input("Выберите действие: ")

    if choice == "1":
        root = add(root, int(input("Введите число: ")))

    elif choice == "2":
        print("Минимум:", find_min(root))

    elif choice == "3":
        print("Максимум:", find_max(root))

    elif choice == "4":
        root, value = remove_min(root)
        print("Удалено:", value)

    elif choice == "5":
        root, value = remove_max(root)
        print("Удалено:", value)

    elif choice == "6":
        other = list(map(int, input("Введите элементы второй кучи: ").split()))
        second = None

        for x in other:
            second = add(second, x)

        root = merge(root, second)
        print("Кучи объединены")

    elif choice == "7":
        print("Дерево кучи:")
        print_tree(root)

    elif choice == "0":
        break

    else:
        print("Неверный выбор")