def run_max_height(solution_class: type, cuboids: list[list[int]]):
    implementation = solution_class()
    return implementation.max_height(cuboids)


def assert_max_height(result: int, expected: int) -> bool:
    assert result == expected
    return True
