def run_mk_average(solution_class: type, operations: list[str], inputs: list[list[int]]):
    obj = None
    results: list[int | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "MKAverage":
            obj = solution_class(*args)
            results.append(None)
        elif op == "addElement" and obj is not None:
            obj.add_element(*args)
            results.append(None)
        elif op == "calculateMKAverage" and obj is not None:
            results.append(obj.calculate_mk_average())
    return results, obj


def assert_mk_average(result: list[int | None], expected: list[int | None]) -> bool:
    assert result == expected
    return True
