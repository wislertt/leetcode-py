def run_min_domino_rotations(solution_class: type, tops: list[int], bottoms: list[int]):
    implementation = solution_class()
    return implementation.min_domino_rotations(tops, bottoms)


def assert_min_domino_rotations(result: int, expected: int) -> bool:
    assert result == expected
    return True
