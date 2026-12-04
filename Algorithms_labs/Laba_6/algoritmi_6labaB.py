# Задание B. Диаметр бинарного дерева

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


# Поиск диаметра дерева
def diameter(root):
    result = 0

    def height(node):
        nonlocal result

        if node is None:
            return 0

        left = height(node.left)
        right = height(node.right)

        result = max(result, left + right)

        return 1 + max(left, right)

    height(root)
    return result


# Основная программа
values = [1, 2, 3, 4, 5]  # - (Здесь можно ввести свои значения)
root = create_tree(values)

print(diameter(root))