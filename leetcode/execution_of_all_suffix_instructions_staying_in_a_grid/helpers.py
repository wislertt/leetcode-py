def run_execute_instructions(solution_class: type, n: int, start_pos: list[int], s: str):
    implementation = solution_class()
    return implementation.execute_instructions(n, start_pos, s)


def assert_execute_instructions(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
