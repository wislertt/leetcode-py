def run_min_skips(solution_class: type, dist: list[int], speed: int, hours_before: int):
    implementation = solution_class()
    return implementation.min_skips(dist, speed, hours_before)


def assert_min_skips(result: int, expected: int) -> bool:
    assert result == expected
    return True
