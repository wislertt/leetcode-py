def run_min_build_time(solution_class: type, blocks: list[int], split: int):
    implementation = solution_class()
    return implementation.min_build_time(blocks, split)


def assert_min_build_time(result: int, expected: int) -> bool:
    assert result == expected
    return True
