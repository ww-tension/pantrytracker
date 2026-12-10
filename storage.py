from datetime import date
import datetime


def archive_records(records: list, older_than_days: int = 30) -> list:
    """Помечает записи о продуктах архивными, не удаляя их.

    Каждая запись — словарь, содержащий дату добавления в формате ISO
    (``date_added``) и признак архивности (``archived``).

    :param records: список записей о продуктах.
    :param older_than_days: записи, чей возраст превышает это значение в днях,
        помечаются архивными. По умолчанию 30 дней.
    :raises TypeError: если ``records`` не список, либо список не содержит
        словарей, либо ``older_than_days`` не является целым неотрицательным.
    :raises ValueError: если ``older_than_days`` отрицательно.
    :return: тот же список ``records``, где у соответствующих записей
        ``archived = True``.
    """
    if not isinstance(records, list):
        raise TypeError("records должен быть списком")

    if not isinstance(older_than_days, int) or isinstance(older_than_days, bool):
        raise TypeError("older_than_days должен быть целым неотрицательным числом")
    if older_than_days < 0:
        raise ValueError("older_than_days не может быть отрицательным")

    for record in records:
        if not isinstance(record, dict):
            raise TypeError("все элементы records должны быть словарями")
        if "date_added" not in record:
            raise KeyError("запись должна содержать поле date_added")

        date_added = record["date_added"]
        if not isinstance(date_added, str):
            raise TypeError("date_added должен быть строкой в формате ISO")

        try:
            added_date = datetime.fromisoformat(date_added)
        except ValueError:
            raise ValueError(f"неверный формат date_added: {date_added!r}")

        age_days = (date.today() - added_date).days

        if age_days > older_than_days and not record.get("archived", False):
            record["archived"] = True

    return records
