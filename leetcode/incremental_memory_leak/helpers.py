def run_mem_leak(solution_class: type, memory1: int, memory2: int):
    implementation = solution_class()
    return implementation.mem_leak(memory1, memory2)


def assert_mem_leak(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
