print("=== 1. Одна куча: +1, +4, x2, порог 92 ===")
def f(s, m):
    if s >= 92: return m % 2 == 0
    if m == 0: return 0
    h = [f(s + 1, m - 1), f(s + 4, m - 1), f(s * 2, m - 1)]
    return any(h) if (m - 1) % 2 == 0 else all(h)

print("19:", [s for s in range(1, 92) if f(s, 2)])                    # 45
print("20:", [s for s in range(1, 92) if not f(s, 1) and f(s, 3)])   # 41 44
print("21:", [s for s in range(1, 92) if not f(s, 2) and f(s, 4)])   # 40

print("\n=== 2. Две кучи: +4, x3, порог 154 (старт 11); 20 и 21 (all) ===")
def f(s1, s2, m):
    if s1 + s2 >= 154: return m % 2 == 0
    if m == 0: return 0
    h = [f(s1 + 4, s2, m - 1), f(s1, s2 + 4, m - 1),
         f(s1 * 3, s2, m - 1), f(s1, s2 * 3, m - 1)]
    return any(h) if (m - 1) % 2 == 0 else all(h)

print("20:", [s2 for s2 in range(1, 143) if not f(11, s2, 1) and f(11, s2, 3)])   # 39 40
print("21:", [s2 for s2 in range(1, 143) if not f(11, s2, 2) and f(11, s2, 4)])   # 41

print("\n=== 3. Задание 19 с неудачным ходом Пети: all() -> any() ===")
def f(s1, s2, m):
    if s1 + s2 >= 133: return m % 2 == 0
    if m == 0: return 0
    h = [f(s1 + 4, s2, m - 1), f(s1, s2 + 4, m - 1),
         f(s1 * 2, s2, m - 1), f(s1, s2 * 2, m - 1)]
    return any(h) if (m - 1) % 2 == 0 else any(h)   # для 19: any() вместо all()

r19 = [s2 for s2 in range(1, 116) if f(17, s2, 2)]
print("19 (any):", r19[:5], "-> минимальное:", r19[0])   # 29
