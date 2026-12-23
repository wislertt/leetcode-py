def run_min_distance(solution_class: type, houses: list[int], k: int):
    implementation = solution_class()
    return implementation.min_distance(houses, k)


def assert_min_distance(result: int, expected: int) -> bool:
    assert result == expected
    return True
