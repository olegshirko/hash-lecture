"""Свой ключ: __hash__, __eq__ и типичные ошибки.

Запуск: python3 03_custom_key.py
"""

from dataclasses import dataclass


class Point:
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x, self.y = x, y

    def __eq__(self, other):
        return isinstance(other, Point) and (self.x, self.y) == (other.x, other.y)

    def __hash__(self):
        return hash((self.x, self.y))

    def __repr__(self):
        return f"Point({self.x}, {self.y})"


p1, p2, p3 = Point(1, 2), Point(1, 2), Point(2, 1)
assert p1 == p2 and hash(p1) == hash(p2)
assert p1 != p3
assert len({p1, p2, p3}) == 2
table = {p1: "a"}
assert table[p2] == "a"
print("Point: {p1, p2, p3} ->", {p1, p2, p3})
print("словарь находит значение по равному ключу p2:", table[p2])

# frozen dataclass делает __eq__ и __hash__ сам.
@dataclass(frozen=True)
class User:
    id: int
    name: str


u1, u2 = User(7, "Аня"), User(7, "Аня")
assert u1 == u2 and hash(u1) == hash(u2)
assert len({u1, u2}) == 1
print("frozen dataclass:", {u1, u2}, "hash =", hash(u1))


# __eq__ без __hash__ -> объект становится unhashable.
class EqOnly:
    def __init__(self, v):
        self.v = v

    def __eq__(self, other):
        return isinstance(other, EqOnly) and self.v == other.v


assert EqOnly.__hash__ is None
try:
    {EqOnly(1)}
except TypeError as exc:
    print("EqOnly в set -> TypeError:", exc)
else:
    raise AssertionError("EqOnly неожиданно хешируется")


# Изменение ключа после вставки ломает поиск.
class MutableKey:
    def __init__(self, v):
        self.v = v

    def __hash__(self):
        return hash(self.v)

    def __eq__(self, other):
        return isinstance(other, MutableKey) and self.v == other.v

    def __repr__(self):
        return f"MutableKey(v={self.v})"


k = MutableKey(1)
mutable_dict = {k: "значение"}
k.v = 2
try:
    mutable_dict[k]
except KeyError:
    print("после k.v = 2 словарь не находит запись: KeyError")
else:
    raise AssertionError("запись нашлась после изменения хеша ключа")

assert len(mutable_dict) == 1
assert k in list(mutable_dict)
print("но запись на месте: len =", len(mutable_dict), "ключи =", list(mutable_dict))


# Порядок вызовов: __hash__ у искомого ключа, затем is, затем __eq__.
class LoudKey:
    def __init__(self, v, verbose=False):
        self.v = v
        self.verbose = verbose

    def __hash__(self):
        if self.verbose:
            print("  __hash__ ->", self.v)
        return 7

    def __eq__(self, other):
        print("  __eq__", self.v, "==", other.v)
        return isinstance(other, LoudKey) and self.v == other.v


stored = LoudKey(1)
loud = {stored: "x"}
print("\nищем тот же объект — is срабатывает раньше __eq__:")
assert loud[stored] == "x"
print("ищем другой объект с тем же хешем:")
probe = LoudKey(1, verbose=True)
assert loud[probe] == "x"
