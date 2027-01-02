demo = "12 25 30 45 50 60 75 80 90 11 22 35 40 55 100 7".split()
open("demo_17.txt", "w", encoding="utf-8").write("\n".join(demo) + "\n")

print("=== 1. Открытие файла: len, min, max ===")
s = list(map(int, open("demo_17.txt")))
print(s)
print("len =", len(s), " min =", min(s), " max =", max(s))

print("\n=== 2. zip: пары и тройки ===")
for a, b in zip(s, s[1:]):
    print("пара:", a, b)
for a, b, c in zip(s, s[1:], s[2:]):
    print("тройка:", a, b, c)

print("\n=== 3. Условие через len списка (ровно один оканчивается на 5) ===")
w = []
for p in zip(s, s[1:], s[2:]):
    if len([el for el in p if el % 10 == 5]) == 1:
        w.append(sum(p))
print(w)

print("\n=== 4. Условие через сложение True/False (ровно два двузначных) ===")
w = []
for a, b, c in zip(s, s[1:], s[2:]):
    if (10 <= a <= 99) + (10 <= b <= 99) + (10 <= c <= 99) == 2:
        w.append(a + b + c)
print(w)

print("\n=== 5. Условие через or (хотя бы один оканчивается на 5) и any ===")
w = []
for a, b in zip(s, s[1:]):
    if a % 10 == 5 or b % 10 == 5:
        w.append(a + b)
print("or:", w)
w = []
for p in zip(s, s[1:], s[2:]):
    if any(el % 10 == 5 for el in p):
        w.append(sum(p))
print("any:", w)

print("\n=== 6. Шаблон: количество и максимум суммы ===")
w = []
for a, b in zip(s, s[1:]):
    if a % 10 == 5 or b % 10 == 5:
        w.append(a + b)
print(len(w), max(w))
