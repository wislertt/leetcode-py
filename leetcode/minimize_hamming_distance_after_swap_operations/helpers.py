def run_minimum_hamming_distance(
    solution_class: type, source: list[int], target: list[int], allowed_swaps: list[list[int]]
):
    implementation = solution_class()
    return implementation.minimum_hamming_distance(source, target, allowed_swaps)


def assert_minimum_hamming_distance(result: int, expected: int) -> bool:
    assert result == expected
    return True
