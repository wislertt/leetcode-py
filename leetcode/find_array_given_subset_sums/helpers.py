def run_recover_array(solution_class: type, n: int, sums: list[int]):
    implementation = solution_class()
    return implementation.recover_array(n, sums)


def assert_recover_array(result: list[int], expected: list[int]) -> bool:
    assert len(result) == len(expected)
    result_sums, expected_sums = [0], [0]
    for a, b in zip(result, expected, strict=True):
        result_sums += [s + a for s in result_sums]
        expected_sums += [s + b for s in expected_sums]
    assert sorted(result_sums) == sorted(expected_sums)
    return True
