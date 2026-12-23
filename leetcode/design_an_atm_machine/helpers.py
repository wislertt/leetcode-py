def run_atm(solution_class: type, operations: list[str], inputs: list[list[int | list[int]]]):
    atm = None
    results: list[list[int] | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "ATM":
            atm = solution_class()
            results.append(None)
        elif op == "deposit" and atm is not None:
            atm.deposit(args[0])
            results.append(None)
        elif op == "withdraw" and atm is not None:
            results.append(atm.withdraw(args[0]))
    return results, atm


def assert_atm(result: list[list[int] | None], expected: list[list[int] | None]) -> bool:
    assert result == expected
    return True
