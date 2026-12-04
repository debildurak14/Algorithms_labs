# Проверка подмножества

def is_subset(arr1, arr2):
    table = set(arr1) # Хэш-таблица

    for item in arr2:
        if item not in table:
            return False

    return True

# Примеры
arr1 = ["a", "b", "c", "d", "e", "f"]
arr2 = ["b", "d", "f"]

print(is_subset(arr1, arr2))  #True

arr3 = ["b", "d", "f", "h"]
print(is_subset(arr1, arr3))  #False