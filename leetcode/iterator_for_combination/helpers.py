def run_combination_iterator(
    solution_class: type, operations: list[str], inputs: list[list[str | int]]
):
    iterator = None
    results: list[str | bool | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "CombinationIterator":
            iterator = solution_class(*args)
            results.append(None)
        elif op == "next" and iterator is not None:
            results.append(iterator.next())
        elif op == "hasNext" and iterator is not None:
            results.append(iterator.has_next())
    return results, iterator


def assert_combination_iterator(
    result: list[str | bool | None], expected: list[str | bool | None]
) -> bool:
    assert result == expected
    return True
