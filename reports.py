def export_markdown(records: list) -> str:
    """Сформирует markdown-таблицу по записям о продуктах.

    Каждая запись должна быть словарём с ключами ``name``, ``quantity``,
    ``unit`` и ``expires_at``. Возвращаемая строка представляет таблицу
    с колонками ``#``, ``Имя``, ``Количество``, ``Ед.`` и ``Срок``.

    :param records: список записей о продуктах.
    :raises TypeError: если ``records`` не является списком.
    :raises ValueError: если список пуст.
    """
    if not isinstance(records, list):
        raise TypeError("records должен быть списком")
    if not records:
        raise ValueError("records не может быть пустым")

    def _cell(value, default: str = "—") -> str:
        """Преобразует значение в строку markdown-клетки."""
        if value is None:
            return default
        return str(value)

    lines = [
        "| # | Имя | Количество | Ед. | Срок |",
        "|---|---|---|---|---|",
    ]
    for index, record in enumerate(records, start=1):
        if not isinstance(record, dict):
            raise TypeError(f"Запись #{index} должна быть словарём, а не {type(record).__name__}")
        name = _cell(record.get("name"))
        quantity = _cell(record.get("quantity"))
        unit = _cell(record.get("unit"))
        expires = _cell(record.get("expires_at"))
        lines.append(f"| {index} | {name} | {quantity} | {unit} | {expires} |")

    return "\n".join(lines)
