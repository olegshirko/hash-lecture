"""Размеры dict и set по мере роста (CPython).

Запуск: python3 05_sizes.py
Числа зависят от версии и сборки CPython; здесь — Python 3.15.3.
"""

import sys


def dict_growth(key_fn, limit=120):
    d = {}
    prev = sys.getsizeof(d)
    points = [(0, prev)]
    for n in range(1, limit + 1):
        d[key_fn(n)] = n
        size = sys.getsizeof(d)
        if size != prev:
            points.append((n, size))
            prev = size
    return points


def set_growth(limit=120):
    s = set()
    prev = sys.getsizeof(s)
    points = [(0, prev)]
    for n in range(1, limit + 1):
        s.add(n * 7919)
        size = sys.getsizeof(s)
        if size != prev:
            points.append((n, size))
            prev = size
    return points


def print_points(title, points):
    print(f"\n{title}:")
    for n, size in points:
        print(f"  {n:>4} элементов -> {size:>6} Б")


print("Python:", sys.version.split()[0])
print_points("Рост dict (int-ключи)", dict_growth(lambda n: n))
print_points("Рост dict (str-ключи)", dict_growth(lambda n: f"k{n}"))
print_points("Рост set", set_growth())

d_int = {i: i for i in range(20)}
d_str = {str(i): i for i in range(20)}
s_20 = set(range(20))
print(
    "\n20 элементов: dict int =", sys.getsizeof(d_int), "Б;",
    "dict str =", sys.getsizeof(d_str), "Б;",
    "set =", sys.getsizeof(s_20), "Б",
)
assert len(d_int) == len(d_str) == len(s_20) == 20
assert sys.getsizeof(d_str) < sys.getsizeof(d_int)

# Удаление не уменьшает таблицу: записи остаются, слоты помечаются dummy.
before = sys.getsizeof(d_int)
for i in range(10):
    del d_int[i]
after = sys.getsizeof(d_int)
print("после удаления 10 из 20 ключей: dict int =", after, "Б (было", before, ")")
assert after == before and len(d_int) == 10

# clear() освобождает таблицу.
d_int.clear()
print("после clear():", sys.getsizeof(d_int), "Б")
assert sys.getsizeof(d_int) < before

s = set(range(20))
s_before = sys.getsizeof(s)
for i in range(10):
    s.discard(i)
print("set: было", s_before, "Б, после удаления 10 элементов —", sys.getsizeof(s), "Б")
assert len(s) == 10
