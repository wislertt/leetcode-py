def run_check_if_exist(solution_class: type, arr: list[int]):
    implementation = solution_class()
    return implementation.check_if_exist(arr)


def assert_check_if_exist(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
