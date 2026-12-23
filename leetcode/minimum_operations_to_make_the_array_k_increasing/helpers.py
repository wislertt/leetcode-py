def run_k_increasing(solution_class: type, arr: list[int], k: int):
    implementation = solution_class()
    return implementation.k_increasing(arr, k)


def assert_k_increasing(result: int, expected: int) -> bool:
    assert result == expected
    return True
