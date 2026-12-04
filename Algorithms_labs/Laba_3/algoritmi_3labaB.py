# Первый неповторяющийся символ

def first_unique(s):
    table = {} # Хранит символы, кол-во повторений

    for char in s:
        table[char] = table.get(char, 0) + 1

    for char in s:
        if table[char] == 1:
            return char

    return None # Если символа нет


# Пример
s = "minimum"
print(first_unique(s))  # n