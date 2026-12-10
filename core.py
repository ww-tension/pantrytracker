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
