def run_num_moves_stones(solution_class: type, a: int, b: int, c: int):
    implementation = solution_class()
    return implementation.num_moves_stones(a, b, c)


def assert_num_moves_stones(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
