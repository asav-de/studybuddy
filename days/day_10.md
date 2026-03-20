# День 10 — Dataclasses, сложные аннотации типов

🏠 [На главную](../README.md) | ⬅️ [День 9](day_09.md) | ➡️ [День 11 — Обработка ошибок](day_11.md)

---

> **Тема проекта сегодня:** создаём `models.py` с dataclasses `Card` и `DiaryEntry` — заменяем «голые» словари на типизированные структуры.

---

## Содержание

- [Зачем это нужно](#зачем-это-нужно)
- [Теория](#теория)
  - [1. Что такое dataclass](#1-что-такое-dataclass)
  - [2. Поля с значениями по умолчанию](#2-поля-с-значениями-по-умолчанию)
  - [3. `Optional` и `None`](#3-optional-и-none)
  - [4. Вложенные аннотации типов (Python 3.9+)](#4-вложенные-аннотации-типов-python-39)
  - [5. `@dataclass(frozen=True)` — неизменяемый dataclass](#5-dataclassfrozentrue--неизменяемый-dataclass)
  - [6. Методы в dataclass](#6-методы-в-dataclass)
  - [7. Конвертация dataclass ↔ dict](#7-конвертация-dataclass--dict)
- [Маленькие задания](#маленькие-задания)
- [Промпт для LLM](#промпт-для-llm)
- [Задание из проекта StudyBuddy](#задание-из-проекта-studybuddy)
  - [Что нужно сделать](#что-нужно-сделать)
  - [Критерий успеха](#критерий-успеха)
- [Итог дня](#итог-дня)

---

## Зачем это нужно

Словарь `{"id": 1, "front": "Hello", "back": "Привет"}` — гибкий, но у него нет «памяти»: ты можешь написать `card["fromt"]` (опечатка) и узнаешь об ошибке только во время выполнения. Dataclass — это структура данных с именованными полями и типами, которую редактор понимает и помогает с ней работать.

**Где используется в реальной жизни:**
- Django ORM Models — это по сути dataclasses с базой данных
- FastAPI Pydantic models — dataclasses с валидацией
- Любой DTO (Data Transfer Object) в современном Python
- Конфигурационные объекты вместо словарей

---

## Теория

### 1. Что такое dataclass

```python
# (иллюстративный пример — не задача!)
from dataclasses import dataclass, field

@dataclass
class Point:
    x: float
    y: float

p = Point(x=3.0, y=4.0)
print(p.x)     # 3.0
print(p)       # Point(x=3.0, y=4.0)  — автоматически!
```

`@dataclass` — декоратор, который автоматически генерирует:
- `__init__` (конструктор)
- `__repr__` (строковое представление)
- `__eq__` (сравнение)

---

### 2. Поля с значениями по умолчанию

```python
# (иллюстративный пример — не задача!)
from dataclasses import dataclass, field

@dataclass
class Config:
    host: str = "localhost"
    port: int = 8080
    debug: bool = False

cfg = Config()                    # все дефолты
cfg2 = Config(port=9000)          # переопределить один
```

Для изменяемых значений по умолчанию (список, словарь) нужен `field(default_factory=...)`:

```python
# (иллюстративный пример — не задача!)
@dataclass
class Todo:
    title: str
    tags: list[str] = field(default_factory=list)  # НЕ tags: list = []  ← ошибка!
```

---

### 3. `Optional` и `None`

В Python 3.10+ для полей которые могут быть `None`:

```python
# (иллюстративный пример — не задача!)
from dataclasses import dataclass

@dataclass
class User:
    name: str
    email: str | None = None    # Python 3.10+ синтаксис
    # или: Optional[str] = None  # старый синтаксис (нужен from typing import Optional)
```

---

### 4. Вложенные аннотации типов (Python 3.9+)

Python 3.9+ позволяет писать аннотации без импорта из `typing`:

```python
# (иллюстративный пример — не задача!)
# Старый стиль (до Python 3.9)
from typing import List, Dict, Optional, Tuple
items: List[str] = []
data: Dict[str, int] = {}

# Новый стиль (Python 3.9+, рекомендуется в 3.14)
items: list[str] = []
data: dict[str, int] = {}
numbers: tuple[int, ...] = (1, 2, 3)
value: str | None = None   # вместо Optional[str]
```

---

### 5. `@dataclass(frozen=True)` — неизменяемый dataclass

```python
# (иллюстративный пример — не задача!)
from dataclasses import dataclass

@dataclass(frozen=True)
class Color:
    r: int
    g: int
    b: int

red = Color(255, 0, 0)
# red.r = 128  ← ошибка! FrozenInstanceError
```

`frozen=True` — создаёт неизменяемый объект, который можно использовать как ключ словаря.

---

### 6. Методы в dataclass

Dataclass — это обычный класс, ты можешь добавлять методы:

```python
# (иллюстративный пример — не задача!)
from dataclasses import dataclass

@dataclass
class Rectangle:
    width: float
    height: float
    
    def area(self) -> float:
        return self.width * self.height
    
    def is_square(self) -> bool:
        return self.width == self.height
```

---

### 7. Конвертация dataclass ↔ dict

```python
# (иллюстративный пример — не задача!)
from dataclasses import dataclass, asdict, astuple

@dataclass
class Point:
    x: float
    y: float

p = Point(1.0, 2.0)
d: dict = asdict(p)    # {"x": 1.0, "y": 2.0}
t: tuple = astuple(p)  # (1.0, 2.0)
```

`asdict()` — критически важен для сериализации в JSON!

---

## Маленькие задания

**Задание 10.1.** Создай dataclass `Book` с полями: `title: str`, `author: str`, `pages: int`, `is_read: bool = False`. Создай 3 экземпляра и выведи их.

**Задание 10.2.** Добавь в `Book` метод `summary() -> str`, который возвращает строку вида: `"'Python Crash Course' by Eric Matthes (560 стр.) [прочитана]"`.

**Задание 10.3.** Создай dataclass `Stats` с полями `attempts: int = 0`, `correct: int = 0`. Добавь метод `percent() -> float` который возвращает процент правильных (0.0 если attempts == 0). Протестируй.

**Задание 10.4.** Создай dataclass `Card` с полями `front: str`, `back: str`. Создай список из трёх карточек. Через `asdict()` конвертируй каждую в словарь и выведи.

---

## Промпт для LLM

```
Я изучаю Python 3.14. Тема: dataclasses, аннотации типов.

Объясни мне:
1. Чем dataclass лучше обычного dict для структурированных данных? 
   Приведи конкретный пример, где dataclass выигрывает.
2. Почему нельзя писать поле: tags: list[str] = [] в dataclass?
   Что такое mutable default argument и почему это проблема?
3. Что такое @dataclass(frozen=True)? В каких случаях это нужно?
4. Разница между str | None и Optional[str]? Что предпочтительнее в Python 3.14?
5. Что делает asdict()? Почему он важен для JSON-сериализации?

Объясняй теорию, примеры — только иллюстративные.
НЕ пиши код моих dataclasses Card и DiaryEntry — я напишу сам.
```

---

## Задание из проекта StudyBuddy

### Что нужно сделать

Создай файл `studybuddy/models.py` с двумя dataclasses.

**`CardStats`** — статистика по карточке:
- `attempts: int = 0`
- `correct: int = 0`
- `last_seen: str | None = None`
- Метод `percent() -> float` — процент правильных ответов (0.0 если attempts == 0)

**`Card`** — карточка:
- `id: int`
- `front: str`
- `back: str`
- `source: str = ""`
- `added_at: str = ""`
- `stats: CardStats = field(default_factory=CardStats)`
- Метод `score_str() -> str` — возвращает `"2/3"` (correct/attempts)

**`DiaryEntry`** — запись дневника:
- `date: str`
- `text: str`
- `used_card_ids: list[int] = field(default_factory=list)`

**Интеграция:**

Обнови `studybuddy/storage.py`:
- Функция конвертации `card_from_dict(data: dict) -> Card` — создаёт Card из словаря
- Функция `card_to_dict(card: Card) -> dict` — использует `asdict()`
- Обнови `load_data()` чтобы возвращать `list[Card]` вместо `list[dict]`
- Обнови `save_data()` чтобы конвертировать карточки через `card_to_dict()`

### Критерий успеха
- Карточки хранятся как объекты `Card`, не как словари
- Сохранение и загрузка работают корректно
- Можно обращаться `card.front` вместо `card["front"]`

---

## Итог дня

Сегодня ты узнал:
- [x] Что такое dataclass и как его объявить
- [x] Поля с дефолтами, `field(default_factory=...)`
- [x] Аннотации `str | None`, `list[str]`, `dict[str, int]` в Python 3.9+ стиле
- [x] `asdict()` для конвертации в словарь (и JSON)
- [x] Добавление методов в dataclass

🏠 [На главную](../README.md) | ⬅️ [День 9](day_09.md) | ➡️ [День 11 — Обработка ошибок](day_11.md)
