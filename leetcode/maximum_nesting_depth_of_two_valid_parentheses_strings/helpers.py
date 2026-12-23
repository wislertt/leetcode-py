def run_max_depth_after_split(solution_class: type, seq: str):
    implementation = solution_class()
    return implementation.max_depth_after_split(seq)


def assert_max_depth_after_split(result: list[int], seq: str, expected_depth: int) -> bool:
    assert len(result) == len(seq)
    open_counts = [0, 0]
    max_depth = 0
    for char, group in zip(seq, result, strict=True):
        assert group in (0, 1)
        open_counts[group] += 1 if char == "(" else -1
        assert open_counts[group] >= 0
        max_depth = max(max_depth, open_counts[group])
    assert open_counts == [0, 0]
    assert max_depth == expected_depth
    return True
