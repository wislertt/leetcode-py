def run_snapshot_array(solution_class: type, operations: list[str], inputs: list[list[int]]):
    snapshot_arr = None
    results: list[int | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "SnapshotArray":
            snapshot_arr = solution_class(*args)
            results.append(None)
        else:
            results.append(getattr(snapshot_arr, op)(*args))
    return results, snapshot_arr


def assert_snapshot_array(result: list[int | None], expected: list[int | None]) -> bool:
    assert result == expected
    return True
