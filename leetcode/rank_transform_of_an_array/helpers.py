def run_array_rank_transform(solution_class: type, arr: list[int]):
    implementation = solution_class()
    return implementation.array_rank_transform(arr)


def assert_array_rank_transform(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
