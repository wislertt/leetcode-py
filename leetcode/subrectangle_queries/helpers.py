from typing import Any


def run_subrectangle_queries(solution_class: type, operations: list[str], inputs: list[list[Any]]):
    queries = None
    results: list[int | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "SubrectangleQueries":
            queries = solution_class(*args)
            results.append(None)
        elif op == "update_subrectangle" and queries is not None:
            queries.update_subrectangle(*args)
            results.append(None)
        elif op == "get_value" and queries is not None:
            results.append(queries.get_value(*args))
    return results, queries


def assert_subrectangle_queries(result: list[int | None], expected: list[int | None]) -> bool:
    assert result == expected
    return True
