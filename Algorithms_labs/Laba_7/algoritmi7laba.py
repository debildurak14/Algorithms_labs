# Лабораторная работа №7
# AVL-деревья

# Узел:
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


def height(node):
    if node is None:
        return 0
    return node.height


def balance(node):  # Разница между left/right
    if node is None:
        return 0
    return height(node.left) - height(node.right)


def right_rotate(y):
    x = y.left
    temp = x.right

    x.right = y
    y.left = temp

    y.height = 1 + max(height(y.left), height(y.right))
    x.height = 1 + max(height(x.left), height(x.right))

    return x


def left_rotate(x):
    y = x.right
    temp = y.left

    y.left = x
    x.right = temp

    x.height = 1 + max(height(x.left), height(x.right))
    y.height = 1 + max(height(y.left), height(y.right))

    return y


# Добавление элемента
def insert(root, key):
    if root is None:
        return Node(key)

    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    else:
        return root

    root.height = 1 + max(height(root.left), height(root.right))
    b = balance(root)

    # Левый-левый случай
    if b > 1 and key < root.left.key:
        return right_rotate(root)

    # Правый-правый случай
    if b < -1 and key > root.right.key:
        return left_rotate(root)

    # Левый-правый случай
    if b > 1 and key > root.left.key:
        root.left = left_rotate(root.left)
        return right_rotate(root)

    # Правый-левый случай
    if b < -1 and key < root.right.key:
        root.right = right_rotate(root.right)
        return left_rotate(root)

    return root


# Поиск минимального элемента
def min_node(root):
    current = root
    while current.left is not None:
        current = current.left
    return current


# Удаление элемента
def delete(root, key):
    if root is None:
        return root

    if key < root.key:
        root.left = delete(root.left, key)
    elif key > root.key:
        root.right = delete(root.right, key)
    else:
        if root.left is None:
            return root.right
        elif root.right is None:
            return root.left

        temp = min_node(root.right)
        root.key = temp.key
        root.right = delete(root.right, temp.key)

    root.height = 1 + max(height(root.left), height(root.right))
    b = balance(root)

    # Левый-левый случай
    if b > 1 and balance(root.left) >= 0:
        return right_rotate(root)

    # Левый-правый случай
    if b > 1 and balance(root.left) < 0:
        root.left = left_rotate(root.left)
        return right_rotate(root)

    # Правый-правый случай
    if b < -1 and balance(root.right) <= 0:
        return left_rotate(root)

    # Правый-левый случай
    if b < -1 and balance(root.right) > 0:
        root.right = right_rotate(root.right)
        return left_rotate(root)

    return root


# Вывод элементов по возрастанию
def print_sorted(root):
    if root is not None:
        print_sorted(root.left)
        print(root.key, end=" ")
        print_sorted(root.right)


# Визуализация дерева
def print_tree(root, level=0, prefix=""):
    if root is None:
        print("Дерево пустое")
        return

    if root.right is not None:
        print_tree(root.right, level + 1, prefix + "    ")

    print(prefix + str(root.key))

    if root.left is not None:
        print_tree(root.left, level + 1, prefix + "    ")


# Главное меню
root = None

while True:
    print("\n--- AVL-ДЕРЕВО ---")
    print("1. Добавить элемент")
    print("2. Удалить элемент")
    print("3. Вывести элементы по возрастанию")
    print("4. Показать дерево")
    print("0. Выход")

    choice = input("Выберите действие: ")

    if choice == "1":
        try:
            key = int(input("Введите число: "))
            root = insert(root, key)
            print("Элемент добавлен!")
            print("\nТекущее дерево:")
            print_tree(root)
        except ValueError:
            print("Ошибка! Введите целое число.")

    elif choice == "2":
        try:
            key = int(input("Введите число для удаления: "))
            if root is None:
                print("Дерево пустое!")
            else:
                root = delete(root, key)
                print("Удаление выполнено!")
                print("\nТекущее дерево:")
                print_tree(root)
        except ValueError:
            print("Ошибка! Введите целое число.")

    elif choice == "3":
        print("Элементы дерева:")
        print_sorted(root)
        print()

    elif choice == "4":
        print("\nТекущее дерево:")
        print_tree(root)

    elif choice == "0":
        print("Программа завершена.")
        break

    else:
        print("Неверный пункт меню!")