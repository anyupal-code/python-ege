from math import isqrt
from fnmatch import *

def is_prime(n):
    for d in range(2, isqrt(n) + 1):
        if n % d == 0: return 0
    return 1

def prime_divisors(n):
    w = []
    for d in range(2, isqrt(n) + 1):
        while n % d == 0:
            w.append(d)
            n //= d
    if n > 1: w.append(n)
    return w

def divisors(n):
    w = []
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            w.append(d)
            w.append(n // d)
    return sorted(set(w))

print("=== 1. is_prime: 1 — простое, 0 — нет ===")
print([is_prime(n) for n in range(2, 20)])

print("\n=== 2. prime_divisors: простые делители с повторениями ===")
for n in (12, 49, 1147, 42):
    print(n, "->", prime_divisors(n))

print("\n=== 3. divisors: делители, кроме 1 и самого числа ===")
for n in (12, 49, 42, 97):
    print(n, "->", divisors(n))

print("\n=== 4. маска '11*223', делятся на 149, до 10**8 ===")
for n in range(149, 10**8 + 1, 149):
    if fnmatch(str(n), '11*223'):
        print(n, n // 149)

print("\n=== 5. произведение ровно двух простых, каждый с «16» (маленькие числа) ===")
for n in range(2, 30000):
    w = prime_divisors(n)
    if len(w) == 2:
        a, b = w
        if str(a).count('16') == 1 and str(b).count('16') == 1:
            print(n, a)

print("\n=== 6. M = min + max простых делителей (не считая самого числа) ===")
for n in (42, 49, 60, 97):
    dl = divisors(n)
    pdl = [el for el in dl if is_prime(el)]
    if pdl:
        print(n, "M =", min(pdl) + max(pdl))
    else:
        print(n, "M = 0")

print("\n=== 7. сколько всего делителей (divisors + 1 и само число) ===")
for n in (60, 97):
    print(n, "делителей:", len(divisors(n)) + 2)
