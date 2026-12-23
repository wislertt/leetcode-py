def run_reconstruct_matrix(solution_class: type, upper: int, lower: int, colsum: list[int]):
    implementation = solution_class()
    return implementation.reconstruct_matrix(upper, lower, colsum)


def assert_reconstruct_matrix(
    result: list[list[int]], expected: list[list[int]], upper: int, lower: int, colsum: list[int]
) -> bool:
    # Any valid matrix is accepted, so check the properties, not equality
    if not expected:
        assert result == []
        return True
    assert len(result) == 2
    top, bottom = result
    assert all(value in (0, 1) for value in [*top, *bottom])
    assert sum(top) == upper
    assert sum(bottom) == lower
    assert [a + b for a, b in zip(top, bottom, strict=True)] == colsum
    return True
