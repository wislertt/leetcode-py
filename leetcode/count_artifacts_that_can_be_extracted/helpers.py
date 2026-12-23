def run_dig_artifacts(
    solution_class: type, n: int, artifacts: list[list[int]], dig: list[list[int]]
):
    implementation = solution_class()
    return implementation.dig_artifacts(n, artifacts, dig)


def assert_dig_artifacts(result: int, expected: int) -> bool:
    assert result == expected
    return True
