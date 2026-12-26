# Лекция: dict и set изнутри

**«dict и set изнутри: хеш-таблицы в Python»**
Python · материалы для практики

## Что в папке

| Путь | Что это |
|---|---|
| `examples/` | Рабочие примеры на стандартной библиотеке: `hash()`, свои ключи, пробирование, размеры, порядок, задачи на dict |
| `practice/` | Самостоятельная практика: `Point`, `HashTable`, `group_anagrams`, `two_sum` |
| `examples/smoke_test.py` | Быстрая проверка, что все примеры запускаются |

## Структура лекции

Идём в своём темпе: два блока, можно проходить последовательно, возвращаться и делать паузы.

### Часть 1. Хеш и ключи

- От локального поиска в `list` к хеш-таблице: почему `dict` и `set` — это O(1) в среднем.
- Что такое хеш; `hash()` в Python: числа, строки, SipHash и `PYTHONHASHSEED`.
- Контракт: `a == b` ⇒ `hash(a) == hash(b)`.
- Что можно положить в ключ; `hashable` ≠ «неизменяемый вообще».
- Свои `__hash__` и `__eq__`, `@dataclass(frozen=True)`; почему ключ нельзя менять после вставки.

### Часть 2. Таблица внутри

- Слоты, маска `hash & mask` и степень двойки.
- Коллизии и пробирование `i = (i * 5 + perturb + 1) & mask`, `perturb >>= 5`.
- `dict`: `indices` + `entries`, порядок вставки с Python 3.7, удаление через `DUMMY`.
- `set`: одна таблица `(hash, key)`, `LINEAR_PROBES = 9`, отсутствие порядка, `frozenset`.
- Рост и память: пороги, `sys.getsizeof`, почему после удаления таблица не сжимается.
- Что происходит при `d[key]`; когда O(1) превращается в O(n).
- `dict` как инструмент: `Counter`, `defaultdict`, `lru_cache`, `two_sum`; связь с Hash Join из `EXPLAIN`.

В конце — практика: свой ключ, своя хеш-таблица и две задачи на `dict`.

## Запуск примеров

```bash
python3 examples/01_linear_vs_hash.py
python3 examples/02_hash_basics.py
python3 examples/03_custom_key.py
python3 examples/04_probes.py
python3 examples/05_sizes.py
python3 examples/06_order.py
python3 examples/07_tools.py
```

Быстрая проверка всего без ручного запуска:

```bash
python3 examples/smoke_test.py
```

Примеры используют только стандартную библиотеку. Нужен Python 3.11+; проверено на CPython 3.15.3.
Числа из `sys.getsizeof` зависят от версии и сборки CPython — на вашей машине ступени роста могут отличаться.

## Самостоятельная практика

В `practice/` лежат заготовки:

- **`Point`** — реализовать `__eq__` и `__hash__`, чтобы равные точки были одним элементом `set` и одним ключом `dict`.
- **`HashTable`** — открытая адресация с пробированием `5·i + perturb + 1`: `__setitem__`, `__getitem__`, `__contains__`, `__delitem__` через `_DUMMY`, `__len__`.
- **`group_anagrams(words)`** и **`two_sum(nums, target)`** — словарь как инструмент.
- **Со звёздочкой:** добавить в `HashTable` рост при заполнении больше 2/3 и проверить, что старые ключи остаются доступны.

Подробное задание и критерии — [`practice/README.md`](practice/README.md). После попытки разбираем решение вместе на занятии.

```bash
cd practice
python3 test_tasks.py   # заготовка — красная; после ваших правок — зелёная
```

## Что подготовить к занятию

1. Прогнать `python3 examples/smoke_test.py` на том компьютере и версии Python, где будете показывать.
2. Убедиться, что доступен `python3` 3.11+; сторонние пакеты и установка не нужны.
3. Для живой демонстрации удобно заранее открыть `examples/` в редакторе:
   `02_hash_basics.py`, `04_probes.py`, `05_sizes.py`, `06_order.py`.

## Проверка кода

```bash
python3 examples/smoke_test.py
cd practice && python3 test_tasks.py   # после выполнения заданий
```
