from typing import Any


def run_find_sum_pairs(solution_class: type, operations: list[str], inputs: list[list[Any]]):
    obj = None
    results: list[int | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "FindSumPairs":
            obj = solution_class(*args)
            results.append(None)
        elif op == "add" and obj is not None:
            obj.add(*args)
            results.append(None)
        elif op == "count" and obj is not None:
            results.append(obj.count(*args))
    return results, obj


def assert_find_sum_pairs(result: list[int | None], expected: list[int | None]) -> bool:
    assert result == expected
    return True
