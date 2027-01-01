from sys import *
from functools import lru_cache
setrecursionlimit(100000)

print("=== 1. База и шаг: цепочная рекурсия (кэш НЕ нужен) ===")
def F(n):
    if n == 1: return 1
    else: return n * F(n - 1)

print(f"F(5) = {F(5)}   # 1*2*3*4*5 = 120")

print("\n=== 2. Ветвление: без кэша дерево вызовов растёт ===")
calls = 0
def F_slow(n):
    global calls
    calls += 1
    if n <= 2: return 2
    else: return F_slow(n - 1) + F_slow(n - 2) + (-1) ** n * (n - 2) ** 2

print(f"F_slow(25) = {F_slow(25)}, вызовов: {calls}   # много уже на n=25")

@lru_cache(None)
def F(n):
    if n <= 2: return 2
    else: return F(n - 1) + F(n - 2) + (-1) ** n * (n - 2) ** 2

print(f"F(2034) - F(2033) - F(2031) - F(2030) = {F(2034) - F(2033) - F(2031) - F(2030)}   # с кэшем мгновенно")

print("\n=== 3. Две функции F и G: обе цепочки, кэш не нужен ===")
def F(n):
    if n >= 21: return F(n - 8) + 1095
    else: return 10 * (G(n - 7) - 36)

def G(n):
    if n >= 22560: return n // 23 + 33
    else: return G(n + 11) - 4

print(f"F(548) = {F(548)}   # №1190")

print("\n=== 4. Три ветки — три if (чётное / нечётное), без elif ===")
def F(n):
    if n < 3: return n
    if n > 2 and n % 2 == 0: return 2 * (n - 1) + F(n - 1) + 2
    if n > 2 and n % 2 == 1: return 2 * (n + 1) + F(n - 2) - 5

print(f"F(32) = {F(32)}   # №1627")

print("\n=== 5. Деление / или // ===")
print("24190 / 30 + 37  =", 24190 / 30 + 37, "  # дробная часть, итог 56.0")
print("24190 // 30 + 37 =", 24190 // 30 + 37, "  # другое число — так нельзя, если деление не нацело")

print("\n=== 6. Прогон циклом снизу вверх (без рекурсии) ===")
n = 2034
f = [0] * (n + 1)
f[1] = 2
f[2] = 2
for i in range(3, n + 1):
    f[i] = f[i - 1] + f[i - 2] + (-1) ** i * (i - 2) ** 2
print(f"dp: F(2034) - F(2033) - F(2031) - F(2030) = {f[2034] - f[2033] - f[2031] - f[2030]}   # 8249924")

print("\n=== 7. Прогрев кэша (вызовы по возрастанию) ===")
@lru_cache(None)
def Fw(n):
    if n <= 2: return 2
    else: return Fw(n - 1) + Fw(n - 2) + (-1) ** n * (n - 2) ** 2

for i in range(1, 2035):
    Fw(i)
print(f"прогрев: Fw(2034) - Fw(2033) - Fw(2031) - Fw(2030) = {Fw(2034) - Fw(2033) - Fw(2031) - Fw(2030)}   # 8249924")

print("\n=== 8. Рекурсия-цепочка -> цикл ===")
f = 1
for i in range(2, 21):
    f = i * f
print(f"20! = {f}")

print("\n=== 9. Сокращение выражения (проверка на бумаге) ===")
print("(F(3238)/2 + F(3237))/F(3236), F(n)=n! -> (3238/2 + 1)*3237 =", int((3238 / 2 + 1) * 3237))
