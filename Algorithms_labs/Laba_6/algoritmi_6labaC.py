# Задание C. Проверка двоюродных братьев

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


# Поиск узла, его глубины и родителя
def find_node(root, value, parent=None, depth=0):
    if root is None:
        return None

    if root.value == value:
        return parent, depth

    left = find_node(root.left, value, root, depth + 1)
    if left is not None:
        return left

    return find_node(root.right, value, root, depth + 1)


# Проверка, являются ли узлы двоюродными братьями
def are_cousins(root, x, y):
    first = find_node(root, x)
    second = find_node(root, y)

    if first is None or second is None:
        return False

    parent1, depth1 = first
    parent2, depth2 = second

    return depth1 == depth2 and parent1 is not parent2


# Основная программа
values = [1, 2, 3, None, 4, None, 5]
root = create_tree(values)

x = 4
y = 5

print(are_cousins(root, x, y))