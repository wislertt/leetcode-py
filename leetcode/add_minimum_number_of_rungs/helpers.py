def run_add_rungs(solution_class: type, rungs: list[int], dist: int):
    implementation = solution_class()
    return implementation.add_rungs(rungs, dist)


def assert_add_rungs(result: int, expected: int) -> bool:
    assert result == expected
    return True
