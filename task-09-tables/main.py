demo = """10 20 30 40 50
12 12 30 45 60
1 3 5 7 9
7 7 7 2 5
22 15 40 43 51
"""

open("demo_9.txt", "w", encoding="utf-8").write(demo)

print("=== 1. Чтение строк и список чисел ===")
for st in open("demo_9.txt"):
    s = list(map(int, st.split()))
    print(s)

print("\n=== 2. Количество строк: все числа различны и 2*(max+min) > суммы остальных трёх ===")
k = 0
for st in open("demo_9.txt"):
    s = list(map(int, st.split()))
    if len(set(s)) == 5:
        if 2 * (max(s) + min(s)) > sum(s) - max(s) - min(s):
            k = k + 1
print(k)

print("\n=== 3. Наименьший номер строки (break) ===")
n = 0
for st in open("demo_9.txt"):
    s = list(map(int, st.split()))
    n = n + 1
    if len(set(s)) == 5:
        if 2 * (max(s) + min(s)) > sum(s) - max(s) - min(s):
            print(n)
            break

print("\n=== 4. Наибольший номер строки (ans, без break) ===")
n = 0
ans = 0
for st in open("demo_9.txt"):
    s = list(map(int, st.split()))
    n = n + 1
    if len(set(s)) == 5:
        if 2 * (max(s) + min(s)) > sum(s) - max(s) - min(s):
            ans = n
print(ans)

print("\n=== 5. Повторяющиеся (p) и неповторяющиеся (np) ===")
for st in open("demo_9.txt"):
    s = list(map(int, st.split()))
    p = [el for el in s if s.count(el) == 2]
    np = [el for el in s if s.count(el) == 1]
    print(s, "| p =", p, "| np =", np)

print("\n=== 6. Строго по возрастанию (a < b < c < d < e) ===")
for st in open("demo_9.txt"):
    a, b, c, d, e = map(int, st.split())
    if a < b < c < d < e:
        print("возрастает:", [a, b, c, d, e])

print("\n=== 7. Арифметическая прогрессия (или квадрат наибольшего > произведения) ===")
demo4 = "1 2 3 4\n2 4 8 16\n5 9 12 20\n"
open("demo4.txt", "w", encoding="utf-8").write(demo4)
k = 0
for st in open("demo4.txt"):
    a, b, c, d = sorted(map(int, st.split()))
    if d * d > a * b * c or b - a == c - b == d - c:
        k = k + 1
print(k)
