"""Факты о hash() в Python: числа, строки, nan и что не хешируется.

Запуск: python3 02_hash_basics.py
"""

import os


def show(title, value):
    print(f"{title:<42} {value}")


show("hash(42)", hash(42))
show("hash(-1)", hash(-1))
show("hash(-2)", hash(-2))
assert hash(-1) == hash(-2) == -2  # -1 зарезервирована под ошибку

P = 2**61 - 1
show("hash(2**61 - 1)", hash(P))
show("hash(2**61 + 4)", hash(2**61 + 4))
assert hash(P) == 0
assert hash(2**61 + 4) == 5

show("hash(1), hash(1.0), hash(True)", (hash(1), hash(1.0), hash(True)))
show("hash(0), hash(0.0), hash(False)", (hash(0), hash(0.0), hash(False)))
assert hash(1) == hash(1.0) == hash(True)
assert hash(0) == hash(0.0) == hash(False)

# Равные ключи обновляют одну запись, а не создают три.
d = {1: "int"}
d[True] = "bool"
d[1.0] = "float"
print("словарь после 1, True, 1.0:", d, "len =", len(d))
assert d == {1: "float"} and len(d) == 1

# Что не хешируется.
bad = [([1, 2], "list"), ({1: 2}, "dict"), ({1, 2}, "set"), (bytearray(b"x"), "bytearray")]
for value, name in bad:
    try:
        hash(value)
    except TypeError as exc:
        print(f"hash({name}) -> TypeError: {exc}")
    else:
        raise AssertionError(f"{name} неожиданно хешируется")

for value, label in [((1, [2]), "tuple c list"), ((1, {"a": 1}), "tuple c dict")]:
    try:
        hash(value)
    except TypeError as exc:
        print(f"hash({label}) -> TypeError: {exc}")
    else:
        raise AssertionError(label)

assert hash((1, 2)) == hash((1, 2))
assert hash(frozenset({1, 2})) == hash(frozenset({1, 2}))
show("hash((1, 2))", hash((1, 2)))
show("hash(frozenset({1, 2}))", hash(frozenset({1, 2})))

# nan не равен даже самому себе, но словарь находит тот же объект через is.
x = float("nan")
nan_dict = {x: "тот же объект"}
assert nan_dict[x] == "тот же объект"
assert x != x
try:
    nan_dict[float("nan")]
except KeyError:
    print("новый nan не найден в словаре: KeyError (x != x и хеш другой)")
else:
    raise AssertionError("новый nan неожиданно нашёлся")

# Строки солируются, числа — нет.
print()
print("PYTHONHASHSEED =", os.environ.get("PYTHONHASHSEED", "(не задан)"))
show('hash("hello")', hash("hello"))
show('hash(b"hello")', hash(b"hello"))
print("Запустите ещё раз: для строк число изменится, для чисел — нет.")
words = ["apple", "banana", "cherry", "date"]
print("порядок set из строк:", list(set(words)))
print("порядок dict из строк:", list({w: len(w) for w in words}))
