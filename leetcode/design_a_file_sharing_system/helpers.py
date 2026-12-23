from typing import Any


def run_file_sharing(solution_class: type, operations: list[str], inputs: list[list[Any]]):
    system = None
    results: list[int | list[int] | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "FileSharing":
            system = solution_class(*args)
            results.append(None)
        elif op == "join" and system is not None:
            results.append(system.join(*args))
        elif op == "leave" and system is not None:
            system.leave(*args)
            results.append(None)
        elif op == "request" and system is not None:
            results.append(system.request(*args))
    return results, system


def assert_file_sharing(
    result: list[int | list[int] | None], expected: list[int | list[int] | None]
) -> bool:
    assert result == expected
    return True
