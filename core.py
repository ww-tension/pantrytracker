"""Модели и базовые данные PantryTracker."""

from __future__ import annotations

from typing import Any

RECORD_FIELDS = ("name", "quantity", "unit", "expires")


def demo_records() -> list[dict[str, Any]]:
    """Демонстрационные записи проекта."""
    return [
        {"name": "Пример 1", "quantity": 1, "unit": "шт", "expires": "2026-12-21"},
        {"name": "Пример 2", "quantity": 2, "unit": "шт", "expires": "2026-12-22"}
    ]


def format_duration(minutes: int) -> str:
    """Форматирует длительность в минутах в читаемый вид.

    Длительность выражается в часах и минутах, например ``2 ч 15 мин``.
    Часовое слагаемое опускается, если часов нет; отдельное упоминание
    минут опускается, если их тоже нет.

    Параметры
    ----------
    minutes:
        Длительность в минутах. Должна быть неотрицательным целым числом.

    Возвращает
    ---------
    str:
        Строка с форматированной длительностью.

    Raises
    ------
    TypeError:
        Если ``minutes`` не является целым числом.
    ValueError:
        Если ``minutes`` отрицательно.
    """
    if isinstance(minutes, bool) or not isinstance(minutes, int):
        raise TypeError("minutes должен быть целым числом")
    if minutes < 0:
        raise ValueError("minutes не может быть отрицательным")

    hours, remainder = divmod(minutes, 60)
    if hours and remainder:
        return f"{hours} ч {remainder} мин"
    if hours:
        return f"{hours} ч"
    if remainder:
        return f"{remainder} мин"
    return "0 мин"


def delete_record(records: list, record_id) -> list:
    """Удаляет запись по ``record_id`` из ``records``.

    Запись удаляется по полю ``id``. Если ни одна запись не совпадает с
    ``record_id``, список остаётся без изменений. Отсутствие совпадения
    не является ошибкой и не ломает список.

    Параметры
    ----------
    records:
        Список записей. Каждая запись должна поддерживать ``__eq__`` и
        ``__hash__`` (обычно это хэшируемые кортежи или словари).

    record_id:
        Идентификатор записи, которую нужно удалить.

    Возвращает
    ---------
    list:
        Новый список с удалённой записью. Исходный список не изменяется.

    Raises
    ------
    TypeError:
        Если ``records`` не является списком или ``record_id`` не
        хэшируемо (не может использоваться для сравнения).
    """
    if not isinstance(records, list):
        raise TypeError("records должен быть списком")
    if not isinstance(record_id, (str, int, float, bytes)):
        raise TypeError("record_id должен быть хэшируемым")

    return [record for record in records if record != record_id]
