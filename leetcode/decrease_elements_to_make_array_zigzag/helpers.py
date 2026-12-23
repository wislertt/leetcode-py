def run_moves_to_make_zigzag(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.moves_to_make_zigzag(nums)


def assert_moves_to_make_zigzag(result: int, expected: int) -> bool:
    assert result == expected
    return True
