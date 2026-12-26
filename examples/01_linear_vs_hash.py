"""Поиск в списке против поиска в словаре и множестве.

Запуск: python3 01_linear_vs_hash.py
"""

import timeit

N = 1_000_000
target = N - 1

lst = list(range(N))
d = {i: i for i in range(N)}
s = set(range(N))

# Список ищет перебором, словарь и множество — по хешу.
assert lst.index(target) == target
assert d[target] == target
assert target in s

list_time = min(timeit.repeat(lambda: lst.index(target), number=3, repeat=5)) / 3
dict_time = min(timeit.repeat(lambda: d[target], number=200_000, repeat=5)) / 200_000
set_time = min(timeit.repeat(lambda: target in s, number=200_000, repeat=5)) / 200_000

print(f"list.index(target): {list_time * 1000:.2f} мс")
print(f"d[target]:          {dict_time * 1e9:.0f} нс")
print(f"target in set:      {set_time * 1e9:.0f} нс")
print(f"dict быстрее list примерно в {list_time / dict_time:.0f} раз")
print("(числа зависят от машины; важен порядок разницы)")
