from typing import Any


def run_distance_limited_paths(
    solution_class: type, operations: list[str], inputs: list[list[Any]]
):
    paths = None
    results: list[bool | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "DistanceLimitedPathsExist":
            paths = solution_class(*args)
            results.append(None)
        elif op == "query" and paths is not None:
            results.append(paths.query(*args))
    return results, paths


def assert_distance_limited_paths(result: list[bool | None], expected: list[bool | None]) -> bool:
    assert result == expected
    return True
