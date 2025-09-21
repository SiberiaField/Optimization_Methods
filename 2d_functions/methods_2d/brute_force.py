

def brute_force(func: callable, left: float, right: float, N: int) -> dict:
    eps = (right - left) / N
    f_calls = 1
    f_min = func(left)
    x_min = curr_x = left + eps
    while curr_x <= right:
        curr_value = func(curr_x)
        f_calls += 1
        if curr_value < f_min:
            f_min = curr_value
            x_min = curr_x
        curr_x += eps
    return {"x_min": x_min, "f_min": f_min, "n": f_calls}


def example_func(x: float) -> float:
    return x**2 + x - 2


if __name__ == "__main__":
    print(brute_force(example_func, -3, 2, 20))
