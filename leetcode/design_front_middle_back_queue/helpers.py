def run_front_middle_back_queue(
    solution_class: type, operations: list[str], inputs: list[list[int]]
):
    queue = None
    results: list[int | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "FrontMiddleBackQueue":
            queue = solution_class()
            results.append(None)
        else:
            results.append(getattr(queue, op)(*args))
    return results, queue


def assert_front_middle_back_queue(result: list[int | None], expected: list[int | None]) -> bool:
    assert result == expected
    return True
