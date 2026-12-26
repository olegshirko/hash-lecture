"""Порядок в dict и отсутствие порядка в set.

Запуск: python3 06_order.py
Запустите несколько раз: порядок set из строк будет меняться.
"""

import os

d = {"a": 1, "b": 2, "c": 3}
print("исходный dict:", list(d))
del d["b"]
print("после del d['b']:", list(d))
d["b"] = 4
print("после повторной вставки:", list(d), d)
assert list(d) == ["a", "c", "b"] and d["b"] == 4

keys = d.keys()
d["d"] = 4
print("живое представление keys():", list(keys))
assert list(keys) == ["a", "c", "b", "d"]

print("reversed(d):", list(reversed(d)))
assert list(reversed(d)) == ["d", "b", "c", "a"]

k, v = d.popitem()
print("popitem():", (k, v), "→ осталось", list(d))
assert (k, v) == ("d", 4)

dedup = list(dict.fromkeys(["b", "a", "b", "c", "a"]))
print("dict.fromkeys убирает дубли и хранит порядок:", dedup)
assert dedup == ["b", "a", "c"]

print("\nset: порядок не гарантируется")
print("list({8, 0}) =", list({8, 0}))
print("list({0, 8}) =", list({0, 8}))
assert {8, 0} == {0, 8}

words = ["apple", "banana", "cherry", "date"]
d_words = {w: len(w) for w in words}
s_words = set(words)
print("\nPYTHONHASHSEED =", os.environ.get("PYTHONHASHSEED", "(не задан)"))
print("dict из слов:", list(d_words))
print("set из слов: ", list(s_words))
assert list(d_words) == words
assert s_words == set(words)
print("Повторите запуск: порядок set может измениться, порядок dict — нет.")
