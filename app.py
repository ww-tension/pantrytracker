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


if __name__ == "__main__":
    main()
