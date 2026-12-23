def run_maximum_even_split(solution_class: type, final_sum: int):
    implementation = solution_class()
    return implementation.maximum_even_split(final_sum)


def assert_maximum_even_split(result: list[int], expected: list[int]) -> bool:
    # Any valid split of maximum length is accepted, in any order
    assert len(result) == len(expected)
    assert len(set(result)) == len(result)
    assert all(value > 0 and value % 2 == 0 for value in result)
    assert sum(result) == sum(expected)
    return True
