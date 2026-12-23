def run_mru_queue(solution_class: type, operations: list[str], inputs: list[list[int]]):
    queue = None
    results: list[int | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "MRUQueue":
            queue = solution_class(*args)
            results.append(None)
        else:
            results.append(getattr(queue, op)(*args))
    return results, queue


def assert_mru_queue(result: list[int | None], expected: list[int | None]) -> bool:
    assert result == expected
    return True
