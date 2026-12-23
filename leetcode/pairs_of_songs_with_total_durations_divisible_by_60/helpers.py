def run_num_pairs_divisible_by_60(solution_class: type, time: list[int]):
    implementation = solution_class()
    return implementation.num_pairs_divisible_by_60(time)


def assert_num_pairs_divisible_by_60(result: int, expected: int) -> bool:
    assert result == expected
    return True
