def run_majority_checker(
    solution_class: type, operations: list[str], inputs: list[list[list[int]] | list[int]]
):
    checker = None
    results: list[int | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "MajorityChecker":
            checker = solution_class(*args)
            results.append(None)
        else:
            results.append(getattr(checker, op)(*args))
    return results, checker


def assert_majority_checker(result: list[int | None], expected: list[int | None]) -> bool:
    assert result == expected
    return True
