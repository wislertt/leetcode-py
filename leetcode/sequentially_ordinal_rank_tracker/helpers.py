def run_sor_tracker(solution_class: type, operations: list[str], inputs: list[list[str | int]]):
    tracker = None
    results: list[str | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "SORTracker":
            tracker = solution_class()
            results.append(None)
        elif op == "add" and tracker is not None:
            tracker.add(*args)
            results.append(None)
        elif op == "get" and tracker is not None:
            results.append(tracker.get())
    return results, tracker


def assert_sor_tracker(result: list[str | None], expected: list[str | None]) -> bool:
    assert result == expected
    return True
