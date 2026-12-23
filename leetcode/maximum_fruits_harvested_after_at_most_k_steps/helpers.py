def run_max_total_fruits(solution_class: type, fruits: list[list[int]], start_pos: int, k: int):
    implementation = solution_class()
    return implementation.max_total_fruits(fruits, start_pos, k)


def assert_max_total_fruits(result: int, expected: int) -> bool:
    assert result == expected
    return True
