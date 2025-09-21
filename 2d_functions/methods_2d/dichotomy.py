

def dichotomy(func: callable, left: float, right: float, delta: float, eps: float) -> tuple[float, float]:
    while (right - left) >= 2 * eps:
        x1 = (left + right) / 2 - delta
        x2 = (left + right) / 2 + delta
        if func(x1) < func(x2):
            right = x2
        else:
            left = x1
    x_min = (left + right) / 2
    return x_min, func(x_min)


def example_func(x: float) -> float:
    return x**2 + x - 2


if __name__ == "__main__":
    print(dichotomy(example_func, -3, 2, 1e-7, 1e-5))
