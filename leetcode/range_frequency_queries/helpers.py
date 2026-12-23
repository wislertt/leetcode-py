from typing import Any


def run_range_frequency_queries(
    solution_class: type, operations: list[str], inputs: list[list[Any]]
):
    range_freq: Any = None
    results: list[Any] = []

    for op, args in zip(operations, inputs, strict=True):
        if op == "RangeFreqQuery":
            range_freq = solution_class(args[0])
            results.append(None)
        elif op == "query":
            assert range_freq is not None
            results.append(range_freq.query(args[0], args[1], args[2]))

    return results


def assert_range_frequency_queries(result: list[Any], expected: list[Any]) -> bool:
    assert result == expected
    return True
