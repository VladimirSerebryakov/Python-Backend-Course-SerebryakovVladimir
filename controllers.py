def operation(a: int | None, b: int | None) -> int | None:
    """Сложить числа или вернуть None, если одного из них нет."""
    if a is None or b is None:
        return None
    return a + b
