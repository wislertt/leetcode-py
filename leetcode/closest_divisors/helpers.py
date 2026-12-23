def run_closest_divisors(solution_class: type, num: int):
    implementation = solution_class()
    return implementation.closest_divisors(num)


def assert_closest_divisors(result: list[int], expected: list[int]) -> bool:
    assert sorted(result) == sorted(expected)
    return True
