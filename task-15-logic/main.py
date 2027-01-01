print("=== 0. Импликация X -> Y на Python: X <= Y ===")
print("True  <= False ->", True <= False, " # из истины не следует ложь")
print("False <= False ->", False <= False)

print("\n=== 1. Делимость: наибольшее A (B = [70; 90]) ===")
res = []
for A in range(1, 1000):
    if all((x % A == 0) or ((70 <= x <= 90) <= (x % 22 != 0)) for x in range(1, 1000)):
        res.append(A)
print("подходящие A:", res, "-> наибольшее:", res[-1])

print("\n=== 1b. Делимость: наименьшее A, (ДЕЛ(x, 9) -> ¬ДЕЛ(x, 6)) ∨ (x + A ≥ 100) ===")
for A in range(1, 1000):
    if all(((x % 9 == 0) <= (x % 6 != 0)) or (x + A >= 100) for x in range(1, 300)):
        print("наименьшее A =", A)
        break

print("\n=== 2. Две переменные: наибольшее A, (x + y ≤ 28) ∨ (y ≤ x + 2) ∨ (y ≥ A) ===")
res = []
for A in range(0, 1000):
    if all((x + y <= 28) or (y <= x + 2) or (y >= A) for x in range(1, 100) for y in range(1, 100)):
        res.append(A)
print("подходящие A:", res, "-> наибольшее:", res[-1])

print("\n=== 2b. Две переменные: наибольшее A, (x > A) ∨ (y > A) ∨ (x + 2y < 80) ===")
res = []
for A in range(0, 1000):
    if all((x > A) or (y > A) or (x + 2 * y < 80) for x in range(0, 100) for y in range(0, 100)):
        res.append(A)
print("подходящие A:", res, "-> наибольшее:", res[-1])

print("\n=== 2c. Две переменные: наименьшее A, (x² + y² > 128) ∨ (y < −x + A) ===")
for A in range(0, 1000):
    if all((x ** 2 + y ** 2 > 128) or (y < -x + A) for x in range(0, 100) for y in range(0, 100)):
        print("наименьшее A =", A)
        break

print("\n=== 3. Отрезки: наименьшая длина A, B=[22;40], C=[32;50] ===")
B = range(22, 41)
C = range(32, 51)
w = []
for start in range(0, 100):
    for end in range(start, 100):
        A = range(start, end + 1)
        if all((x in A) or ((x in B) == (x in C)) for x in range(0, 100)):
            w.append(end - start)
print("подходящие длины:", sorted(set(w)), "-> наименьшая:", min(w))

print("\n=== 4. Вещественный x: удвоенные координаты, B=[290;750], C=[135;675] ===")
B = range(580, 1501)
C = range(270, 1351)
w = []
for x in range(270, 1501):
    A = range(0, 0)
    if not (((not (x in B)) and (x in C)) <= (((not (x in A)) and (x in C)) <= (x in B))):
        w.append(x)
print("обязательные x (удвоенные):", min(w), "...", max(w))
print("длина A =", (max(w) + 1) // 2 - min(w) // 2, " # 155 (без удвоения было бы 154)")

print("\n=== 4b. Почему без удвоения получается 154 ===")
print("целые точки: A = [135; 289] проходит проверку (289 — ещё вне B, 290 — уже в B)")
print("но x = 289.5 тоже в C и не в B, а в [135; 289] не попадает -> нужно до 290")
print("длина: 289 - 135 =", 289 - 135, "; правильно: 290 - 135 =", 290 - 135)

print("\n=== 5. Не по шаблону: (x·y < A) ∨ (5·x < y) ∨ (486 ≤ x) ===")
mx = 0
for x in range(486):
    for y in range(5 * x + 1):
        if x * y > mx:
            mx = x * y
print("mx =", mx, "-> A =", mx + 1)

print("\n=== 6. Не по шаблону: (3x + 4y ≠ 84 882) ∨ (x < y) ∨ (A < x) ===")
w = []
for x in range(0, 84882 // 3 + 1):
    if (84882 - 3 * x) % 4 == 0:
        y = (84882 - 3 * x) // 4
        if x >= y:
            w.append(x)
print("min x =", min(w), "-> A =", min(w) - 1)

print("\n=== 7. Треугольник и max ===")
def TREUG(n, m, k):
    return n + m > k and n + k > m and m + k > n

res = []
for A in range(1, 200):
    if all(not ((TREUG(x, 11, 18) == (not (max(x, 5) > 15))) and TREUG(x, A, 5)) for x in range(1, 200)):
        res.append(A)
print("подходящие A:", res, "-> наибольшее:", res[-1])
