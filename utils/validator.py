def parse_float(value: str, name: str = "Значення") -> float:
    """Парсить рядок у float, кидає ValueError з зрозумілим повідомленням."""
    value = value.strip().replace(",", ".")
    if not value:
        raise ValueError(f"{name}: поле не може бути порожнім")
    try:
        return float(value)
    except ValueError:
        raise ValueError(f"{name}: '{value}' — не є числом")


def parse_float_list(text: str, name: str = "Список", count: int = 11) -> list[float]:
    """
    Парсить рядок з числами (через пробіл, кому або крапку з комою).
    Очікує рівно count чисел.
    """
    text = text.strip().replace(";", " ").replace(",", " ")
    parts = text.split()
    if len(parts) != count:
        raise ValueError(
            f"{name}: очікується {count} чисел, введено {len(parts)}"
        )
    result = []
    for i, p in enumerate(parts):
        p = p.replace(",", ".")
        try:
            result.append(float(p))
        except ValueError:
            raise ValueError(f"{name}[{i}]: '{p}' — не є числом")
    return result
