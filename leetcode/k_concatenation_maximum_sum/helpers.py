def run_k_concatenation_max_sum(solution_class: type, arr: list[int], k: int):
    implementation = solution_class()
    return implementation.k_concatenation_max_sum(arr, k)


def assert_k_concatenation_max_sum(result: int, expected: int) -> bool:
    assert result == expected
    return True
