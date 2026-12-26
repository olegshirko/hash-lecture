"""Пробирование в CPython: формула, коллизии и счётчики вызовов __eq__.

Запуск: python3 04_probes.py
"""

PERTURB_SHIFT = 5
LINEAR_PROBES = 9


def probe_sequence(h, mask, count):
    """Последовательность слотов для dict: i = (5*i + perturb + 1) & mask."""
    sequence = []
    perturb = h
    i = h & mask
    for _ in range(count):
        sequence.append(i)
        perturb >>= PERTURB_SHIFT
        i = (i * 5 + perturb + 1) & mask
    return sequence


print("mask = 7 (таблица размера 8):")
for h in (0x00, 0x1F):
    print(f"  h = 0x{h:02x}:", " → ".join(map(str, probe_sequence(h, 7, 8))))

# На таблице размера 8 последовательность обходит все слоты без повторов.
assert set(probe_sequence(0, 7, 8)) == set(range(8))
assert set(probe_sequence(0x1F, 7, 8)) == set(range(8))
assert len(set(probe_sequence(0x1F, 31, 8))) == 8


class Colliding:
    comparisons = 0

    def __init__(self, v):
        self.v = v

    def __hash__(self):
        return 0  # худший случай: все ключи идут в одну последовательность

    def __eq__(self, other):
        Colliding.comparisons += 1
        return isinstance(other, Colliding) and self.v == other.v

    def __repr__(self):
        return f"Key({self.v})"


N = 100
Colliding.comparisons = 0
d = {Colliding(i): i for i in range(N)}
insert_comparisons = Colliding.comparisons
expected = N * (N - 1) // 2
print(f"\nвставка {N} ключей с __hash__ = 0: {insert_comparisons} вызовов __eq__")
print(f"ожидание n·(n−1)/2 = {expected}")
assert insert_comparisons == expected
assert len(d) == N

Colliding.comparisons = 0
try:
    d[Colliding(999)]
except KeyError:
    pass
miss_comparisons = Colliding.comparisons
print("поиск отсутствующего ключа:", miss_comparisons, "сравнений")
assert miss_comparisons == N

Colliding.comparisons = 0
assert d[Colliding(N - 1)] == N - 1
hit_comparisons = Colliding.comparisons
print("поиск последнего ключа:     ", hit_comparisons, "сравнений")
assert hit_comparisons == N

# set при коллизиях дополнительно проверяет соседние слоты (LINEAR_PROBES = 9).
# Блоки соседних проб перекрываются, поэтому сравнений может быть даже больше,
# чем у dict, — зато соседние слоты читаются из кэша быстрее.
Colliding.comparisons = 0
s = {Colliding(i) for i in range(N)}
set_comparisons = Colliding.comparisons
print("set из тех же 100 ключей:    ", set_comparisons, "вызовов __eq__ при вставке")
print("(больше, чем у dict: блоки соседних проб перекрываются)")
assert len(s) == N

print("\nВывод: при плохом хеше таблица вырождается в линейный поиск.")
print("Хороший __hash__ распределяет ключи по слотам и держит цепочки короткими.")
