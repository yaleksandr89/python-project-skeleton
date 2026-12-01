def repeat(value: str, count: int) -> str:
    """Repeat a string from zero to ten times."""
    if not 0 <= count <= 10:
        raise ValueError("count must be between 0 and 10")
    return value * count
