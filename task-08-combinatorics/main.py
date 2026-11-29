from itertools import product

# 1. Основы: перебор слов
print("=== 1. Перебор слов ===")
for word in product(sorted('АБВ'), repeat=2):
    print(''.join(word))
print("\n")

# 2. Нумерация (через переменную n)
print("=== 2. Нумерация (через n) ===")
n = 0
for word in product(sorted('АБВ'), repeat=3):
    n += 1
    s = ''.join(word)
    if s == 'БАВ':
        print(f'Слово БАВ стоит на позиции {n}')
        break

# 3. Нумерация (альтернатива: enumerate)
print("\n=== 3. Нумерация (через enumerate — альтернатива) ===")
for index, word in enumerate(product(sorted('АБВ'), repeat=3), start=1):
    s = ''.join(word)
    if s == 'БАВ':
        print(f'Слово БАВ стоит на позиции {index}')
        break

# 4. Подсчет количества
print("\n=== 4. Подсчет количества ===")
k = 0
for word in product(sorted('АБВ'), repeat=3):
    s = ''.join(word)
    if s[0] == 'А':
        k += 1
print(f'Слов, начинающихся на А: {k}')

# 5. Работа с числами (как со строками)
print("\n=== 5. Числа как строки ===")
# Перебираем цифры как символы, проверяем на ведущий ноль
k = 0
for word in product('0123456789', repeat=3):
    s = ''.join(word)
    if s[0] != '0': # проверка на ведущий ноль
        k += 1
print(f'Трехзначных чисел (без ведущего нуля): {k}')

# 6. Работа с числами (как с числами)
print("\n=== 6. Числа как числа ===")
# Перебираем цифры как числа (range(10)) — элементы кортежа уже int
k = 0
for number in product(range(10), repeat=3):
    if number[0] != 0: # проверка на ведущий ноль
        k += 1
print(f'Трехзначных чисел (через числа): {k}')

# 7. Сложное условие (две буквы А, не стоящие рядом)
print("\n=== 7. Сложное условие ===")
k = 0
for word in product(sorted('АБВ'), repeat=3):
    s = ''.join(word)
    # Ровно две А, и они не стоят рядом
    if s.count('А') == 2 and 'АА' not in s:
        k += 1
print(f'Слов с двумя А, стоящими не рядом: {k}')

# 8. Символы не повторяются
print("\n=== 8. Символы не повторяются ===")
k = 0
for word in product('123', repeat=3):
    s = ''.join(word)
    # Множество хранит только уникальные символы
    if len(set(s)) == len(s):
        k += 1
print(f'Строк без повторов: {k}')

# 9. Не начинается с заданных букв
print("\n=== 9. Не начинается с заданных букв ===")
k = 0
for word in product(sorted('АБВ'), repeat=3):
    s = ''.join(word)
    if s[0] not in 'АБ':
        k += 1
print(f'Слов, не начинающихся с А и Б: {k}')
