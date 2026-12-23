def run_find_kth_positive(solution_class: type, arr: list[int], k: int):
    implementation = solution_class()
    return implementation.find_kth_positive(arr, k)


def assert_find_kth_positive(result: int, expected: int) -> bool:
    assert result == expected
    return True
