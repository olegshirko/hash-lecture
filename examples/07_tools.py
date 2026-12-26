"""dict и set как рабочий инструмент: Counter, defaultdict, lru_cache, two_sum.

Запуск: python3 07_tools.py
"""

from collections import Counter, defaultdict
from functools import lru_cache

words = ["кот", "ток", "кто", "дом", "мод", "сом", "ток"]
counts = Counter(words)
print("Counter:", counts.most_common(3))
assert counts["ток"] == 2 and counts.most_common(1)[0] == ("ток", 2)

groups = defaultdict(list)
for word in words:
    groups["".join(sorted(word))].append(word)
anagrams = {key: sorted(value) for key, value in sorted(groups.items())}
print("анаграммы:", anagrams)
key_cat = "".join(sorted("кот"))
key_house = "".join(sorted("дом"))
assert anagrams[key_cat] == sorted(["кот", "ток", "кто", "ток"])
assert anagrams[key_house] == ["дом", "мод"]

# O(n): словарь помнит, где уже виден нужный элемент.
def two_sum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:
            return (seen[need], i)
        seen[x] = i
    return None


assert two_sum([2, 7, 11, 15], 9) == (0, 1)
assert two_sum([3, 2, 4], 6) == (1, 2)
assert two_sum([1, 2, 3], 10) is None
print("two_sum([2, 7, 11, 15], 9) =", two_sum([2, 7, 11, 15], 9))


# lru_cache кеширует результаты по кортежу аргументов.
calls = 0


@lru_cache(maxsize=None)
def fib(n):
    global calls
    calls += 1
    return n if n < 2 else fib(n - 1) + fib(n - 2)


assert fib(30) == 832040
assert calls == 31
print("fib(30) =", fib(30), "; вызовов тела:", calls, ";", fib.cache_info())
