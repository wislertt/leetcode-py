def run_get_strongest(solution_class: type, arr: list[int], k: int):
    implementation = solution_class()
    return implementation.get_strongest(arr, k)


def assert_get_strongest(result: list[int], expected: list[int]) -> bool:
    assert sorted(result) == sorted(expected)
    return True
