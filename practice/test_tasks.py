"""Тесты практики.

Запуск:
    python3 test_tasks.py   # заготовка падает; после выполнения заданий — зелёные
"""

import importlib.util
import sys
import unittest
from pathlib import Path


def load_module(path):
    spec = importlib.util.spec_from_file_location("tasks_under_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_ARG = sys.argv[1] if len(sys.argv) > 1 else None
_PATH = Path(_ARG) if _ARG else Path(__file__).parent / "tasks.py"
tasks = load_module(_PATH)


class CollidingKey:
    """Все ключи получают один и тот же хеш — проверка пробирования и dummy."""

    def __init__(self, value):
        self.value = value

    def __hash__(self):
        return 0

    def __eq__(self, other):
        return isinstance(other, CollidingKey) and self.value == other.value

    def __repr__(self):
        return f"CollidingKey({self.value})"


class PointTests(unittest.TestCase):
    def test_equal_points_share_hash(self):
        p, q = tasks.Point(1, 2), tasks.Point(1, 2)
        self.assertEqual(p, q)
        self.assertEqual(hash(p), hash(q))
        self.assertNotEqual(p, tasks.Point(2, 1))
        self.assertNotEqual(p, object())

    def test_point_as_key_and_member(self):
        p, q, r = tasks.Point(1, 2), tasks.Point(1, 2), tasks.Point(2, 1)
        self.assertEqual(len({p, q, r}), 2)
        d = {p: "a"}
        self.assertEqual(d[q], "a")
        self.assertIn(q, d)


class HashTableTests(unittest.TestCase):
    def test_basic_operations(self):
        t = tasks.HashTable()
        self.assertEqual(len(t), 0)

        t["a"] = 1
        t["b"] = 2
        self.assertEqual(len(t), 2)
        self.assertEqual(t["a"], 1)
        self.assertEqual(t["b"], 2)
        self.assertIn("a", t)
        self.assertNotIn("c", t)

        t["a"] = 10
        self.assertEqual(len(t), 2)
        self.assertEqual(t["a"], 10)

        with self.assertRaises(KeyError):
            t["missing"]
        with self.assertRaises(KeyError):
            del t["missing"]

        del t["a"]
        self.assertEqual(len(t), 1)
        self.assertNotIn("a", t)
        self.assertEqual(t["b"], 2)

        t["a"] = 99
        self.assertEqual(len(t), 2)
        self.assertEqual(t["a"], 99)

    def test_many_int_keys(self):
        t = tasks.HashTable(capacity=32)
        for i in range(15):
            t[i * 1000] = i
        self.assertEqual(len(t), 15)
        for i in range(15):
            self.assertEqual(t[i * 1000], i)
        for i in range(0, 15, 2):
            del t[i * 1000]
        self.assertEqual(len(t), 7)
        for i in range(15):
            if i % 2 == 0:
                self.assertNotIn(i * 1000, t)
            else:
                self.assertEqual(t[i * 1000], i)

    def test_collisions_and_dummy(self):
        t = tasks.HashTable(capacity=32)
        keys = [CollidingKey(i) for i in range(12)]
        for i, key in enumerate(keys):
            t[key] = i * 10
        self.assertEqual(len(t), 12)
        for i, key in enumerate(keys):
            self.assertEqual(t[key], i * 10)

        # Удаляем из середины цепочки: соседи по пробированию должны остаться доступны.
        del t[keys[3]]
        self.assertEqual(len(t), 11)
        self.assertNotIn(keys[3], t)
        for i, key in enumerate(keys):
            if i == 3:
                continue
            self.assertEqual(t[key], i * 10)

        # Вставка после удаления не ломает поиск.
        fresh = CollidingKey(100)
        t[fresh] = -1
        self.assertEqual(len(t), 12)
        self.assertEqual(t[fresh], -1)
        for i, key in enumerate(keys):
            if i == 3:
                continue
            self.assertEqual(t[key], i * 10)

    def test_equal_but_distinct_key(self):
        t = tasks.HashTable(capacity=16)
        t[CollidingKey(5)] = "x"
        self.assertEqual(t[CollidingKey(5)], "x")
        self.assertIn(CollidingKey(5), t)
        t[CollidingKey(5)] = "y"
        self.assertEqual(len(t), 1)
        self.assertEqual(t[CollidingKey(5)], "y")


class TasksTests(unittest.TestCase):
    def test_group_anagrams(self):
        words = ["кот", "ток", "дом", "мод", "кто"]
        groups = tasks.group_anagrams(words)
        self.assertEqual(
            sorted(sorted(v) for v in groups.values()),
            [["дом", "мод"], ["кот", "кто", "ток"]],
        )
        self.assertEqual(tasks.group_anagrams([]), {})

    def test_two_sum(self):
        self.assertEqual(tasks.two_sum([2, 7, 11, 15], 9), (0, 1))
        self.assertEqual(tasks.two_sum([3, 2, 4], 6), (1, 2))
        self.assertEqual(tasks.two_sum([3, 3], 6), (0, 1))
        self.assertIsNone(tasks.two_sum([1, 2, 3], 10))
        self.assertIsNone(tasks.two_sum([], 0))
        self.assertEqual(tasks.two_sum([-1, -3, 5, 2], 2), (1, 2))


if __name__ == "__main__":
    print(f"Файл: {_PATH}")
    unittest.main(argv=[sys.argv[0], "-v"])
