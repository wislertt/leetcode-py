def run_sum_of_three(solution_class: type, num: int):
    implementation = solution_class()
    return implementation.sum_of_three(num)


def assert_sum_of_three(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
