def run_circular_permutation(solution_class: type, n: int, start: int):
    implementation = solution_class()
    return implementation.circular_permutation(n, start)


def assert_circular_permutation(result: list[int], n: int, start: int) -> bool:
    # Any valid permutation is accepted, so check its properties
    assert len(result) == 1 << n
    assert result[0] == start
    assert sorted(result) == list(range(1 << n))
    following = [*result[1:], result[0]]
    assert all((a ^ b).bit_count() == 1 for a, b in zip(result, following, strict=True))
    return True
