"""Практика к лекции «dict и set изнутри».

Допишите реализации. Запуск тестов:
    python3 test_tasks.py   # проверить ваш файл
"""

_EMPTY = object()
_DUMMY = object()
PERTURB_SHIFT = 5


class Point:
    """Точка на плоскости — неизменяемый по смыслу ключ.

    TODO: реализуйте __eq__ и __hash__ так, чтобы:
      - две точки с одинаковыми x и y были равны;
      - равные точки давали одинаковый хеш;
      - точка могла быть ключом dict и элементом set.
    """

    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x, self.y = x, y

    def __eq__(self, other):
        raise NotImplementedError("реализуйте Point.__eq__")

    def __hash__(self):
        raise NotImplementedError("реализуйте Point.__hash__")


class HashTable:
    """Хеш-таблица с открытой адресацией и пробированием как в CPython.

    Ёмкость фиксирована (степень двойки), больше 2/3 таблицы заполнять не надо:
    для тестов этого достаточно. Поля:
      self._keys   — ключ, _EMPTY (никогда не был занят) или _DUMMY (удалён)
      self._hashes — сохранённый хеш ключа
      self._values — значение
      self._mask   — capacity - 1
      self._used   — число живых ключей
    """

    def __init__(self, capacity=64):
        if capacity < 4 or capacity & (capacity - 1) != 0:
            raise ValueError("capacity должна быть степенью двойки >= 4")
        self._keys = [_EMPTY] * capacity
        self._hashes = [0] * capacity
        self._values = [None] * capacity
        self._mask = capacity - 1
        self._used = 0

    def __len__(self):
        return self._used

    def _probe(self, h):
        """TODO: вернуть генератор слотов.

        Первый слот: h & self._mask.
        Следующие: perturb >>= 5; i = (i * 5 + perturb + 1) & self._mask.
        """
        raise NotImplementedError("реализуйте HashTable._probe")

    def _find(self, key, h):
        """TODO: вернуть слот с ключом key или None.

        Идём по self._probe(h): на _DUMMY продолжаем, на _EMPTY
        останавливаемся (ключа нет). Сравниваем хеш, затем key is stored,
        затем ==.
        """
        raise NotImplementedError("реализуйте HashTable._find")

    def __setitem__(self, key, value):
        """TODO: вставить или обновить key -> value.

        При коллизиях идём по _probe(h). Если встретили _DUMMY, запоминаем
        первый такой слот. Останавливаемся на _EMPTY: если ключ не нашли,
        кладём пару в первый _DUMMY или в этот _EMPTY. Новый ключ
        увеличивает self._used, обновление существующего — нет.
        """
        raise NotImplementedError("реализуйте HashTable.__setitem__")

    def __getitem__(self, key):
        """TODO: вернуть значение или поднять KeyError(key)."""
        raise NotImplementedError("реализуйте HashTable.__getitem__")

    def __contains__(self, key):
        """TODO: вернуть True/False."""
        raise NotImplementedError("реализуйте HashTable.__contains__")

    def __delitem__(self, key):
        """TODO: пометить слот как _DUMMY, очистить значение, уменьшить _used.

        Для отсутствующего ключа — KeyError(key).
        """
        raise NotImplementedError("реализуйте HashTable.__delitem__")


def group_anagrams(words):
    """TODO: вернуть dict: подпись -> список слов в исходном порядке.

    Анаграммы должны попасть в одну группу. Пустой список -> {}.
    """
    raise NotImplementedError("реализуйте group_anagrams")


def two_sum(nums, target):
    """TODO: вернуть (i, j) с i < j и nums[i] + nums[j] == target, иначе None.

    Один проход по списку, словарь как память о уже увиденных числах.
    """
    raise NotImplementedError("реализуйте two_sum")
