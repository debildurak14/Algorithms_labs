# Задание A. Проверка симметричности дерева

# Класс узла бинарного дерева
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# Создание дерева из списка
def create_tree(values):
    if not values or values[0] is None:
        return None

    root = Node(values[0])
    queue = [root]
    i = 1

    while queue and i < len(values):
        node = queue.pop(0)

        if i < len(values) and values[i] is not None:
            node.left = Node(values[i])
            queue.append(node.left)
        i += 1

        if i < len(values) and values[i] is not None:
            node.right = Node(values[i])
            queue.append(node.right)
        i += 1

    return root


# Проверка зеркального отражения
def is_mirror(left, right):
    if left is None and right is None:
        return True
    if left is None or right is None:
        return False

    return (left.value == right.value
            and is_mirror(left.left, right.right)
            and is_mirror(left.right, right.left))


# Проверка всего дерева
def is_symmetric(root):
    if root is None:
        return True
    return is_mirror(root.left, root.right)


# Основная программа
values = [1, 2, 2, 3, 4, 4, 3]  # - (Здесь можно ввести свои значения)
root = create_tree(values)

print(is_symmetric(root))