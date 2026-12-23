from typing import Any


def run_encrypter(solution_class: type, operations: list[str], inputs: list[list[Any]]):
    encrypter = None
    results: list[str | int | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "Encrypter":
            encrypter = solution_class(*args)
            results.append(None)
        elif op == "encrypt" and encrypter is not None:
            results.append(encrypter.encrypt(*args))
        elif op == "decrypt" and encrypter is not None:
            results.append(encrypter.decrypt(*args))
    return results, encrypter


def assert_encrypter(result: list[str | int | None], expected: list[str | int | None]) -> bool:
    assert result == expected
    return True
