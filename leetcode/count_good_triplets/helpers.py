def run_count_good_triplets(solution_class: type, arr: list[int], a: int, b: int, c: int):
    implementation = solution_class()
    return implementation.count_good_triplets(arr, a, b, c)


def assert_count_good_triplets(result: int, expected: int) -> bool:
    assert result == expected
    return True
