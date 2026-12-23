def run_minimum_weight(
    solution_class: type, n: int, edges: list[list[int]], src1: int, src2: int, dest: int
):
    implementation = solution_class()
    return implementation.minimum_weight(n, edges, src1, src2, dest)


def assert_minimum_weight(result: int, expected: int) -> bool:
    assert result == expected
    return True
