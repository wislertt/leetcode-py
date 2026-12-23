def run_valid_path(
    solution_class: type, n: int, edges: list[list[int]], source: int, destination: int
):
    implementation = solution_class()
    return implementation.valid_path(n, edges, source, destination)


def assert_valid_path(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
