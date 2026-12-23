from typing import Any


def run_bank(solution_class: type, operations: list[str], inputs: list[list[Any]]):
    bank = None
    results: list[bool | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "Bank":
            bank = solution_class(*args)
            results.append(None)
        elif bank is not None:
            results.append(getattr(bank, op)(*args))
    return results, bank


def assert_bank(result: list[bool | None], expected: list[bool | None]) -> bool:
    assert result == expected
    return True
