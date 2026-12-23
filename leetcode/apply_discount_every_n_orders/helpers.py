from typing import Any


def run_cashier(solution_class: type, operations: list[str], inputs: list[list[Any]]):
    cashier = None
    results: list[float | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "Cashier":
            cashier = solution_class(*args)
            results.append(None)
        elif op == "getBill" and cashier is not None:
            results.append(cashier.get_bill(*args))
    return results, cashier


def assert_cashier(result: list[float | None], expected: list[float | None]) -> bool:
    assert len(result) == len(expected)
    for got, want in zip(result, expected, strict=True):
        if want is None:
            assert got is None
        else:
            assert got is not None
            assert abs(got - want) <= 1e-5
    return True
