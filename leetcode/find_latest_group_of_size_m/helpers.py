def run_find_latest_step(solution_class: type, arr: list[int], m: int):
    implementation = solution_class()
    return implementation.find_latest_step(arr, m)


def assert_find_latest_step(result: int, expected: int) -> bool:
    assert result == expected
    return True
