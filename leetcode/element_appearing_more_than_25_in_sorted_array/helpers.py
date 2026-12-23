def run_find_special_integer(solution_class: type, arr: list[int]):
    implementation = solution_class()
    return implementation.find_special_integer(arr)


def assert_find_special_integer(result: int, expected: int) -> bool:
    assert result == expected
    return True
