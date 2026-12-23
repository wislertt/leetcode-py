def run_min_days(solution_class: type, bloom_day: list[int], m: int, k: int):
    implementation = solution_class()
    return implementation.min_days(bloom_day, m, k)


def assert_min_days(result: int, expected: int) -> bool:
    assert result == expected
    return True
