"""Модели и базовые данные PantryTracker."""

from __future__ import annotations

from dataclasses import field
from pathlib import Path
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


def check_integrity(records: list) -> list[str]:
    """Проверяет целостность списка записей pantry.

    Находит записи с пустыми обязательными полями и записи с некорректными
    значениями полей ``name``, ``quantity``, ``unit`` и ``expires``.

    Параметры
    ----------
    records:
        Список записей. Каждая запись должна быть словарём, содержащим
        обязательные поля из ``RECORD_FIELDS``.

    Возвращает
    ---------
    list[str]:
        Список сообщений об ошибках. Каждое сообщение описывает конкретную
        запись и проблемное поле. Если список не содержит проблем,
        возвращается пустой список.

    Raises
    ------
    TypeError:
        Если ``records`` не является списком.
    """
    if not isinstance(records, list):
        raise TypeError("records должен быть списком")

    problems: list[str] = []
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            problems.append(f"Запись #{index}: не словарь")
            continue
        for field in RECORD_FIELDS:
            if field not in record:
                problems.append(f"Запись #{index}: отсутствует поле '{field}'")
                continue
            if record[field] is None:
                problems.append(f"Запись #{index}: поле '{field}' равно None")
                continue
            if not record[field].strip():
                problems.append(f"Запись #{index}: пустое поле '{field}'")
                continue
            if not _is_valid_value(field, record[field]):
                problems.append(
                    f"Запись #{index}: некорректное значение '{field}'"
                )
    return problems

def _is_valid_value(field: str, value: Any) -> bool:
    """Проверяет, что значение поля имеет допустимый формат.

    Параметры
    ----------
    field:
        Имя проверяемого поля.

    value:
        Значение поля.

    Возвращает
    ---------
    bool:
        ``True``, если значение допустимо, иначе ``False``.
    """
    if field == "name":
        return isinstance(value, str)
    if field == "quantity":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if field == "unit":
        return isinstance(value, str)
    if field == "expires":
        return isinstance(value, str)
    return True


def default_settings(
    data_dir: str | Path = "pantry_data",
    page_size: int = 10,
    date_format: str = "%Y-%m-%d",
) -> dict[str, Any]:
    """Настройки проекта PantryTracker по умолчанию.

    Возвращает словарь с базовыми параметрами приложения:
    путь к директории с данными, размер страницы при выводе списков
    и формат даты, используемый при импорте и экспорте записей.

    Параметры
    ----------
    data_dir:
        Путь к директории, где хранятся данные проекта. По умолчанию —
        ``"pantry_data"``. Если путь не существует, он будет создан.
        Должен быть строкой или объектом ``Path``.

    page_size:
        Количество записей, отображаемых на одной странице. По умолчанию
        ``10``. Должен быть неотрицательным целым числом.

    date_format:
        Формат даты для работы с полями ``expires``. По умолчанию
        ``"%Y-%m-%d"`` (например, ``"2026-12-21"``). Должен быть строкой.

    Возвращает
    ---------
    dict[str, Any]:
        Словарь с ключами ``"data_dir"``, ``"page_size"`` и
        ``"date_format"``.

    Raises
    ------
    TypeError:
        Если ``data_dir`` не строка и не ``Path``, ``page_size`` не
        целое число или ``date_format`` не строка.
    ValueError:
        Если ``page_size`` отрицательное.
    """
    if not isinstance(data_dir, (str, Path)):
        raise TypeError("data_dir должен быть строкой или Path")
    if isinstance(page_size, bool) or not isinstance(page_size, int):
        raise TypeError("page_size должен быть целым числом")
    if page_size < 0:
        raise ValueError("page_size не может быть отрицательным")
    if not isinstance(date_format, str):
        raise TypeError("date_format должен быть строкой")

    return {
        "data_dir": Path(data_dir),
        "page_size": page_size,
        "date_format": date_format,
    }


def _record_id(record: dict[str, Any]) -> int:
    """Извлекает идентификатор записи из словаря.

    Идентификатор берётся из поля ``"id"``. Если поле отсутствует,
    генерируется новый уникальный идентификатор, чтобы добавленная
    запись не конфликтовала с уже существующими.

    Параметры
    ----------
    record:
        Словарь с данными записи.

    Возвращает
    ---------
    int:
        Уникальный идентификатор записи.
    """
    existing_id = record.get("id")
    if existing_id is None:
        return int(len(records) + 1)
    return int(existing_id)

def add_record(records: list, record: dict[str, Any]) -> list:
    """Добавляет новую запись в список, не допуская дубликатов по id.

    Новая запись создаётся как копия ``record`` и добавляется в список,
    если её идентификатор не встречается среди уже существующих записей.
    Если дубликат обнаружен, исходный список остаётся без изменений и
    возвращается пустой список, чтобы не вводить в заблуждение.

    Параметры
    ----------
    records:
        Список записей, в который добавляется новая запись.

    record:
        Словарь с данными новой записи. Должен быть мутабельным, чтобы
        можно было безопасно скопировать его содержимое.

    Возвращает
    ---------
    list:
        Новый список с добавленной записью, либо пустой список, если
        добавление отклонено из-за дубликата id.

    Raises
    ------
    TypeError:
        Если ``records`` не список, ``record`` не словарь или
        ``record`` не содержит обязательных полей из ``RECORD_FIELDS``.
    ValueError:
        Если ``id`` в ``record`` не является целым числом.
    """
    if not isinstance(records, list):
        raise TypeError("records должен быть списком")
    if not isinstance(record, dict):
        raise TypeError("record должен быть словарём")

    for field in RECORD_FIELDS:
        if field not in record:
            raise TypeError(f"record должен содержать поле {field!r}")

    new_id = _record_id(record)

    for existing in records:
        if isinstance(existing, dict) and _record_id(existing) == new_id:
            return []

    new_record = dict(record)
    new_record["id"] = new_id
    return records + [new_record]
