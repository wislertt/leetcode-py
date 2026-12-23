def run_skiplist(solution_class: type, operations: list[str], inputs: list[list[int]]):
    skiplist = None
    results: list[bool | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "Skiplist":
            skiplist = solution_class()
            results.append(None)
        elif op == "add" and skiplist is not None:
            skiplist.add(args[0])
            results.append(None)
        elif op == "search" and skiplist is not None:
            results.append(skiplist.search(args[0]))
        elif op == "erase" and skiplist is not None:
            results.append(skiplist.erase(args[0]))
    return results, skiplist


def assert_skiplist(result: list[bool | None], expected: list[bool | None]) -> bool:
    assert result == expected
    return True
