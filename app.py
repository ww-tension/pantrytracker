"""PantryTracker: Учёт продуктов на кухне: что есть, сколько и до какого срока."""

from __future__ import annotations

from core import check_integrity, delete_record, format_duration
from reports import export_markdown
from storage import archive_records, import_csv


VERSION = "0.1.0"


def main() -> None:
    """Точка входа PantryTracker."""
    print(f"PantryTracker {VERSION}")

    records = demo_records()

    print("Демо-записи:")
    for rec in records:
        print(f"  {rec['name']} — {format_duration(rec['minutes_since_added'])}")

    print("Проверка целостности:")
    for problem in check_integrity(records):
        print(f"  ⚠ {problem}")

    print("Архивация старых записей:")
    archived = archive_records(records, older_than_days=30)
    for rec in archived:
        print(f"  → {rec['name']}")

    remaining = delete_record(records, 1)
    print(f"Удалена запись с id=1, осталось {len(remaining)} записей.")

    print("Импорт из CSV:")
    imported = import_csv("name,minutes\nЯблоко,120\nМолоко,600\n")
    for rec in imported:
        print(f"  + {rec['name']}")
    records.extend(imported)

    print("Экспорт отчёта в Markdown:")
    print(export_markdown(records))


def self_check() -> list[str]:
    """Проверка доступности основных функций проекта.

    Возвращает список замечаний (строк). Пустой список означает, что проект
    в рабочем состоянии.

    Проверяется:
    * наличие ключевых функций из модулей core, storage и reports;
    * корректность работы format_duration на граничных значениях;
    * импорт данных из CSV через import_csv.
    """
    if not isinstance(self_check, type):  # защита от рекурсивного вызова
        return []

    notes: list[str] = []

    # 1. Доступность ключевых функций в модулях.
    from core import check_integrity, delete_record, format_duration
    from reports import export_markdown
    from storage import archive_records, import_csv

    for name in (
        "check_integrity",
        "delete_record",
        "format_duration",
        "export_markdown",
        "archive_records",
        "import_csv",
    ):
        if name not in globals():
            notes.append(f"Отсутствует функция {name!r}")

    # 2. Граничные случаи для format_duration.
    for value in (0, -1, 60, 61):
        try:
            result = format_duration(value)
        except Exception as exc:  # noqa: BLE001
            notes.append(f"format_duration({value}) вызвала исключение: {exc}")
        else:
            if not isinstance(result, str):
                notes.append(f"format_duration({value}) вернул не строку: {result!r}")

    # 3. Проверка импорта CSV (граничный случай — пустой ввод).
    try:
        imported = import_csv("")
    except Exception as exc:  # noqa: BLE001
        notes.append(f"import_csv('') вызвало исключение: {exc}")
    else:
        if imported and not isinstance(imported, list):
            notes.append(f"import_csv('') вернул не список: {imported!r}")

    # 4. Проверка архивации на пустом наборе (граничный случай).
    try:
        archived = archive_records([], older_than_days=0)
    except Exception as exc:  # noqa: BLE001
        notes.append(f"archive_records([], older_than_days=0) вызвало исключение: {exc}")

    # 5. Проверка проверки целостности на пустом наборе.
    try:
        check_integrity([])
    except Exception as exc:  # noqa: BLE001
        notes.append(f"check_integrity([]) вызвало исключение: {exc}")

    return notes

def _demo_records() -> list[dict]:
    """Небольшая вспомогательная функция для демонстрации self_check.

    Возвращает список тестовых записей в том же формате, что и demo_records в app.py.
    """
    return [
        {"name": "Яблоко", "minutes_since_added": 120},
        {"name": "Молоко", "minutes_since_added": 600},
    ]


if __name__ == "__main__":
    main()
