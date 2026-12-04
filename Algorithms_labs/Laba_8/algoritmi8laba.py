# Лабораторная работа №8
# Красно-черные деревья

RED = "Красный"
BLACK = "Черный"


# Создание узла
class Node:
    def __init__(self, key, color=RED):
        self.key = key
        self.color = color
        self.left = None
        self.right = None
        self.parent = None


class RBTree:
    def __init__(self):
        self.nil = Node(None, BLACK)
        self.nil.left = self.nil
        self.nil.right = self.nil
        self.nil.parent = self.nil
        self.root = self.nil

    # Левый поворот
    def left_rotate(self, x):
        y = x.right
        x.right = y.left

        if y.left != self.nil:
            y.left.parent = x

        y.parent = x.parent

        if x.parent == self.nil:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y

        y.left = x
        x.parent = y

    # Правый поворот
    def right_rotate(self, y):
        x = y.left
        y.left = x.right

        if x.right != self.nil:
            x.right.parent = y

        x.parent = y.parent

        if y.parent == self.nil:
            self.root = x
        elif y == y.parent.right:
            y.parent.right = x
        else:
            y.parent.left = x

        x.right = y
        y.parent = x

    # Добавление элемента
    def insert(self, key):
        z = Node(key)
        z.left = self.nil
        z.right = self.nil

        parent = self.nil
        current = self.root

        while current != self.nil:
            parent = current

            if key < current.key:
                current = current.left
            elif key > current.key:
                current = current.right
            else:
                return False

        z.parent = parent

        if parent == self.nil:
            self.root = z
        elif key < parent.key:
            parent.left = z
        else:
            parent.right = z

        self.insert_fix(z)
        return True

    # Балансировка после добавления
    def insert_fix(self, z):
        while z.parent.color == RED:
            if z.parent == z.parent.parent.left:
                uncle = z.parent.parent.right

                if uncle.color == RED:
                    z.parent.color = BLACK
                    uncle.color = BLACK
                    z.parent.parent.color = RED
                    z = z.parent.parent
                else:
                    if z == z.parent.right:
                        z = z.parent
                        self.left_rotate(z)

                    z.parent.color = BLACK
                    z.parent.parent.color = RED
                    self.right_rotate(z.parent.parent)

            else:
                uncle = z.parent.parent.left

                if uncle.color == RED:
                    z.parent.color = BLACK
                    uncle.color = BLACK
                    z.parent.parent.color = RED
                    z = z.parent.parent
                else:
                    if z == z.parent.left:
                        z = z.parent
                        self.right_rotate(z)

                    z.parent.color = BLACK
                    z.parent.parent.color = RED
                    self.left_rotate(z.parent.parent)

        self.root.color = BLACK

    # Поиск элемента
    def search(self, key):
        current = self.root

        while current != self.nil and current.key != key:
            if key < current.key:
                current = current.left
            else:
                current = current.right

        return current

    # Поиск минимального элемента
    def minimum(self, node):
        while node.left != self.nil:
            node = node.left
        return node

    # Замена одного поддерева другим
    def transplant(self, u, v):
        if u.parent == self.nil:
            self.root = v
        elif u == u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v

        v.parent = u.parent

    # Удаление элемента
    def delete(self, key):
        z = self.search(key)

        if z == self.nil:
            return False

        y = z
        old_color = y.color

        if z.left == self.nil:
            x = z.right
            self.transplant(z, z.right)

        elif z.right == self.nil:
            x = z.left
            self.transplant(z, z.left)

        else:
            y = self.minimum(z.right)
            old_color = y.color
            x = y.right

            if y.parent == z:
                x.parent = y
            else:
                self.transplant(y, y.right)
                y.right = z.right
                y.right.parent = y

            self.transplant(z, y)
            y.left = z.left
            y.left.parent = y
            y.color = z.color

        if old_color == BLACK:
            self.delete_fix(x)

        return True

    # Балансировка после удаления
    def delete_fix(self, x):
        while x != self.root and x.color == BLACK:

            if x == x.parent.left:
                w = x.parent.right

                if w.color == RED:
                    w.color = BLACK
                    x.parent.color = RED
                    self.left_rotate(x.parent)
                    w = x.parent.right

                if w.left.color == BLACK and w.right.color == BLACK:
                    w.color = RED
                    x = x.parent
                else:
                    if w.right.color == BLACK:
                        w.left.color = BLACK
                        w.color = RED
                        self.right_rotate(w)
                        w = x.parent.right

                    w.color = x.parent.color
                    x.parent.color = BLACK
                    w.right.color = BLACK
                    self.left_rotate(x.parent)
                    x = self.root

            else:
                w = x.parent.left

                if w.color == RED:
                    w.color = BLACK
                    x.parent.color = RED
                    self.right_rotate(x.parent)
                    w = x.parent.left

                if w.right.color == BLACK and w.left.color == BLACK:
                    w.color = RED
                    x = x.parent
                else:
                    if w.left.color == BLACK:
                        w.right.color = BLACK
                        w.color = RED
                        self.left_rotate(w)
                        w = x.parent.left

                    w.color = x.parent.color
                    x.parent.color = BLACK
                    w.left.color = BLACK
                    self.right_rotate(x.parent)
                    x = self.root

        x.color = BLACK

    # Вывод элементов по возрастанию
    def print_sorted(self, node):
        if node != self.nil:
            self.print_sorted(node.left)
            print(node.key, end=" ")
            self.print_sorted(node.right)

    # Визуализация дерева
    def print_tree(self, node, level=0):
        if node == self.nil:
            return

        self.print_tree(node.right, level + 1)

        color = "К" if node.color == RED else "Ч"
        print("    " * level + str(node.key) + " (" + color + ")")

        self.print_tree(node.left, level + 1)


# Главное меню программы
tree = RBTree()

while True:
    print("\n--- КРАСНО-ЧЕРНОЕ ДЕРЕВО ---")
    print("1. Добавить элемент")
    print("2. Удалить элемент")
    print("3. Вывести элементы по возрастанию")
    print("4. Показать дерево")
    print("0. Выход")

    choice = input("Выберите действие: ")

    if choice == "1":
        try:
            key = int(input("Введите число: "))

            if tree.insert(key):
                print("Элемент добавлен!")
            else:
                print("Такой элемент уже существует!")

            print("\nТекущее дерево:")
            tree.print_tree(tree.root)

        except ValueError:
            print("Введите целое число!")

    elif choice == "2":
        try:
            key = int(input("Введите число для удаления: "))

            if tree.delete(key):
                print("Элемент удален!")
            else:
                print("Элемент не найден!")

            print("\nТекущее дерево:")
            tree.print_tree(tree.root)

        except ValueError:
            print("Введите целое число!")

    elif choice == "3":
        print("Элементы дерева:")
        tree.print_sorted(tree.root)
        print()

    elif choice == "4":
        print("\nТекущее дерево:")
        if tree.root == tree.nil:
            print("Дерево пустое!")
        else:
            tree.print_tree(tree.root)

    elif choice == "0":
        print("Программа завершена.")
        break

    else:
        print("Неверный пункт меню!")