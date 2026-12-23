def run_min_stone_sum(solution_class: type, piles: list[int], k: int):
    implementation = solution_class()
    return implementation.min_stone_sum(piles, k)


def assert_min_stone_sum(result: int, expected: int) -> bool:
    assert result == expected
    return True
