def run_sample_stats(solution_class: type, nonzero_counts: dict[int, int]):
    count = [nonzero_counts.get(k, 0) for k in range(256)]
    implementation = solution_class()
    return implementation.sample_stats(count)


def assert_sample_stats(result: list[float], expected: list[float]) -> bool:
    assert len(result) == len(expected)
    for got, want in zip(result, expected, strict=True):
        assert abs(got - want) <= 1e-5
    return True
