import math
def calculate_y1(a: float, c: float) -> float:
    """
    Y1 = sqrt(a + c) + 1/(a + c)
    ValueError if (a + c)<=0
    """
    s = a + c
    if s <= 0:
        raise ValueError(f"(a + c) має бути > 0, отримано: {s}")
    return math.sqrt(s) + 1/s