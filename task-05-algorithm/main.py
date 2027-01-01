print("=== 1. Двоичная запись и обратный перевод ===")
n = 13
nb = bin(n)[2:]
print(f"n = {n}, bin(n)[2:] = {nb!r}, int(nb, 2) = {int(nb, 2)}")

print("\n=== 2. Срезы ===")
nb = '11011'
print(f"nb        = {nb!r}")
print(f"nb[2:]    = {nb[2:]!r}   # отбросить 2 левых символа")
print(f"nb[-2:]   = {nb[-2:]!r}   # 2 последних символа")
print(f"nb[-3:]   = {nb[-3:]!r}   # 3 последних символа")
print("'10' + nb[2:] + '0' =", repr('10' + nb[2:] + '0'), " # замена левых + дописать 0")

print("\n=== 3. Троичная запись (и четверичная) ===")
def f(n):
    r = ''
    while n > 0:
        r = str(n % 3) + r
        n = n // 3
    return r

def f4(n):
    r = ''
    while n > 0:
        r = str(n % 4) + r
        n = n // 4
    return r

print(f"f(12) = {f(12)!r}  -> int('110', 3) = {int('110', 3)}")
print(f"f4(11) = {f4(11)!r} -> int('23', 4) = {int('23', 4)}")


print("\n=== 4. Поиск N: минимальное (break) ===")
for n in range(1, 300):
    nb = bin(n)[2:]
    if nb.count('1') % 2 == 0:
        nb = '11' + nb[2:] + '0'
    else:
        nb = '10' + nb[2:] + '1'
    r = int(nb, 2)
    if r > 231:
        print(f"минимальное N с R > 231: n = {n}, R = {r}")
        break


print("\n=== 5. Поиск N: максимальное (весь список, последняя строка — ответ) ===")
out = []
for n in range(1, 300):
    nb = bin(n)[2:]
    if nb.count('1') % 2 == 0:
        nb = '11' + nb[2:] + '0'
    else:
        nb = '10' + nb[2:] + '1'
    r = int(nb, 2)
    if r < 171:
        out.append(n)
print(f"максимальное N с R < 171: {out[-1]} (всего подходящих {len(out)})")


print("\n=== 6. Поиск R: список + min (R немонотонен по N) ===")
s = []
for n in range(28, 300):
    nb = bin(n)[2:]
    if nb.count('1') % 2 == 0:
        nb = '10' + nb[2:] + '0'
    else:
        nb = '11' + nb[2:] + '1'
    s.append(int(nb, 2))
print(f"минимальное R при N > 27: {min(s)}")


print("\n=== 7. Троичная задача: минимальное нечётное R > 520 ===")
s = []
for n in range(1, 300):
    nb = f(n)
    if n % 3 == 0:
        nb = nb + nb[-2:]
    else:
        nb = nb + f(sum(int(el) for el in nb) * 2)
    r = int(nb, 3)
    if r > 520 and r % 2 == 1:
        s.append(r)
print(f"минимальное нечётное R > 520: {min(s)}")


print("\n=== 8. Четверичная задача: максимальное N с R < 261 ===")
for n in range(1, 300):
    nb = f4(n)
    if n % 4 == 0:
        nb = nb + nb[-2:]
    else:
        nb = nb + f4((n % 4) * 2)
    r = int(nb, 4)
    if r < 261:
        last = n
print(f"максимальное N с R < 261: {last}")
