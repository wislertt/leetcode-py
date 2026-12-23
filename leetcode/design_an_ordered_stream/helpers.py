def run_ordered_stream(solution_class: type, operations: list[str], inputs: list[list[int | str]]):
    stream = None
    results: list[list[str] | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "OrderedStream":
            stream = solution_class(*args)
            results.append(None)
        elif op == "insert" and stream is not None:
            results.append(stream.insert(*args))
    return results, stream


def assert_ordered_stream(result: list[list[str] | None], expected: list[list[str] | None]) -> bool:
    assert result == expected
    return True
