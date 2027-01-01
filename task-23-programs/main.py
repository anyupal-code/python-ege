print("=== 1. Общий вид: команды +1 и *2 ===")
def f(n, k):
    if n == k: return 1
    if n > k: return 0
    return f(n + 1, k) + f(n * 2, k)

print("f(2, 39) =", f(2, 39))

print("\n=== 2. Поменяй местами: из 101 в 154 ===")
def f(n, k):
    if n == k: return 1
    if n > k: return 0
    ns = str(n)
    if int(ns[-2]) < int(ns[-1]):
        return f(n + 1, k) + f(int(ns[:-2] + ns[-1] + ns[-2]), k)
    return f(n + 1, k)

print("f(101, 154) =", f(101, 154))

print("\n=== 3. Замени цифру (1 -> 2): из 11 в 92 ===")
def f(n, k):
    if n == k: return 1
    if n > k: return 0
    ns = str(n)
    if '1' in ns:
        return f(n + 1, k) + f(int(ns.replace('1', '2')), k)
    return f(n + 1, k)

print("f(11, 92) =", f(11, 92))

print("\n=== 4. Не содержит 14: +1, *2, *3, из 2 в 39 ===")
def f(n, k):
    if n == k: return 1
    if n > k: return 0
    if n == 14: return 0
    return f(n + 1, k) + f(n * 2, k) + f(n * 3, k)

print("f(2, 39) =", f(2, 39))

print("\n=== 5. Содержит 33: из 8 в 69 ===")
def f(n, k):
    if n == k: return 1
    if n > k: return 0
    ns = str(n)
    if '1' in ns:
        return f(n + 1, k) + f(int(ns.replace('1', '3')), k)
    return f(n + 1, k)

print("f(8, 33) =", f(8, 33), " f(33, 69) =", f(33, 69), " ответ =", f(8, 33) * f(33, 69))

print("\n=== 6. Уменьшение: вычти 3 / 8, //2; из 76 в 12 через 41, не 73 ===")
def f(n, k):
    if n == k: return 1
    if n < k: return 0
    if n == 73: return 0
    return f(n - 3, k) + f(n - 8, k) + f(n // 2, k)

print("f(76, 41) * f(41, 12) =", f(76, 41) * f(41, 12))

print("\n=== 7. Содержит 32 и 49, не содержит 15, 50, 62: из 8 в 73 ===")
def f(n, k):
    if n == k: return 1
    if n > k: return 0
    if n == 15: return 0
    if n == 50: return 0
    if n == 62: return 0
    return f(n + 3, k) + f(n + 7, k) + f(n * 2, k)

print("f(8, 32) * f(32, 49) * f(49, 73) =", f(8, 32) * f(32, 49) * f(49, 73))

print("\n=== 8. Замени цифру единиц на 9 (если 0, 1, 7, 8): из 16 в 94 через 49, не 64 ===")
def f(n, k):
    if n == k: return 1
    if n > k: return 0
    if n == 64: return 0
    ns = str(n)
    if ns[-1] in '0178':
        return f(n + 3, k) + f(int(ns[:-1] + '9'), k)
    return f(n + 3, k)

print("f(16, 49) * f(49, 94) =", f(16, 49) * f(49, 94))

print("\n=== 9. Ровно одна команда C (счётчик): из 2 в 25, не содержит 9 ===")
def f(n, k, c):
    if n == 9: return 0
    if n > k: return 0
    if n == k: return 1 if c == 1 else 0
    if c == 0:
        return f(n + 1, k, c) + f(n + 3, k, c) + f(n * 2, k, c + 1)
    else:
        return f(n + 1, k, c) + f(n + 3, k, c)

print("f(2, 25, 0) =", f(2, 25, 0))
