def run_can_reach(solution_class: type, arr: list[int], start: int):
    implementation = solution_class()
    return implementation.can_reach(arr, start)


def assert_can_reach(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
