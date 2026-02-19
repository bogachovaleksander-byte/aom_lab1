import math
def solve_quadratic() -> tuple[list[float], str]:
    """
    57.567x^2 - 11.675x - 34.114 = 0
    """
    # a = 1
    # b = 2
    # c = 1
    a = 57.567
    b = -11.675
    c = -34.114
    D = b**2 - 4*a*c
    if D < 0:
        return [], f"Дискримінант D = {D:.4f} < 0 — дійсних коренів немає"
    elif D == 0:
        x = -b / (2 * a)
        return [x], f"D = 0, один корінь: x = {x:.6f}"
    else:
        x1 = (-b + math.sqrt(D)) / (2 * a)
        x2 = (-b - math.sqrt(D)) / (2 * a)
        return sorted([x1, x2]), f"D = {D:.4f} > 0, два корені"