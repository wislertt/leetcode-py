def run_single_divisor_triplet(solution_class: type, nums: list[int]):
    implementation = solution_class()
    return implementation.single_divisor_triplet(nums)


def assert_single_divisor_triplet(result: int, expected: int) -> bool:
    assert result == expected
    return True
