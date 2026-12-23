def run_trim_mean(solution_class: type, arr: list[int]):
    implementation = solution_class()
    return implementation.trim_mean(arr)


def assert_trim_mean(result: float, expected: float) -> bool:
    assert abs(result - expected) <= 1e-5
    return True
