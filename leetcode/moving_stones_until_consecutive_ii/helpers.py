def run_num_moves_stones_ii(solution_class: type, stones: list[int]):
    implementation = solution_class()
    return implementation.num_moves_stones_ii(stones)


def assert_num_moves_stones_ii(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
