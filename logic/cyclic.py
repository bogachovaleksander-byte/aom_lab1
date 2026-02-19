def calculate_f_scalar(a_list: list[float], c_list: list[float],
                        f_val: float, g_list: list[float]) -> tuple[float, list[dict]]:
    """
    f = sum_{i=0}^{10} (a_i^2 + 56 * c_i * f * g_i)
    Повертає (загальна сума, таблиця кроків)
    """
    if len(a_list) < 11 or len(c_list) < 11 or len(g_list) < 11:
        raise ValueError("Потрібно щонайменше 11 значень для a, c та g (i = 0..10)")

    total = 0
    steps = []
    for i in range(11):
        term = a_list[i] ** 2 + 56 * c_list[i] * f_val * g_list[i]
        total += term
        steps.append({"i": i, "a_i": a_list[i], "c_i": c_list[i], "g_i": g_list[i], "term": term})
    return total, steps
