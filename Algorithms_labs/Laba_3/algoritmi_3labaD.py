# Проверка анаграммы

def is_anagram(s, t):
    if len(s) != len(t): # Проверяем длину строк
        return False

    table = {}

    for char in s:
        table[char] = table.get(char, 0) + 1

    for char in t:
        if char not in table:
            return False

        table[char] -= 1

        if table[char] < 0:
            return False

    return True


# Примеры
print(is_anagram("анаграмма", "амгармана"))  # True
print(is_anagram("анаграмма", "грамм"))      # False

# Тест-кейсы
print(is_anagram("стол", "солт"))            # True
print(is_anagram("конюшня", "нюошняк"))      # True
print(is_anagram("одеяло", "яд"))            # False
print(is_anagram("манитор", "ротинам"))      # True
print(is_anagram("тоемони", "монитор"))      # False