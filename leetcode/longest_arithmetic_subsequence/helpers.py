def run_longest_arith_seq_length(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.longest_arith_seq_length(nums)


def assert_longest_arith_seq_length(result: int, expected: int) -> bool:
    assert result == expected
    return True
