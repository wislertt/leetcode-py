def run_can_arrange(solution_class: type, arr: list[int], k: int):
    implementation = solution_class()
    return implementation.can_arrange(arr, k)


def assert_can_arrange(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
