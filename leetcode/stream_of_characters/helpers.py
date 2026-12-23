def run_stream_checker(
    solution_class: type, operations: list[str], inputs: list[list[str] | list[list[str]]]
):
    checker = None
    results: list[bool | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "StreamChecker":
            checker = solution_class(args[0])
            results.append(None)
        elif op == "query" and checker is not None:
            results.append(checker.query(args[0]))
    return results, checker


def assert_stream_checker(result: list[bool | None], expected: list[bool | None]) -> bool:
    assert result == expected
    return True
