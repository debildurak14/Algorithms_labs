# Длина самого длинного палиндрома

def longest_palindrome(s):
    table = {} # Считает кол-во буквы

    for char in s:
        table[char] = table.get(char, 0) + 1

    length = 0
    center = False

    for count in table.values():
        length += (count // 2) * 2 # Сколько букв можно исп. в парах

        if count % 2 == 1:
            center = True

    if center:
        length += 1

    return length


# Примеры
print(longest_palindrome("abccccdd"))  # 7
print(longest_palindrome("a"))         # 1
print(longest_palindrome("aAbBABba"))  # 8