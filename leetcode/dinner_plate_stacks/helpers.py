def run_dinner_plate_stacks(solution_class: type, operations: list[str], inputs: list[list[int]]):
    plates = None
    results: list[int | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "DinnerPlates":
            plates = solution_class(*args)
            results.append(None)
        elif op == "push" and plates is not None:
            plates.push(*args)
            results.append(None)
        elif op == "pop" and plates is not None:
            results.append(plates.pop())
        elif op == "popAtStack" and plates is not None:
            results.append(plates.pop_at_stack(*args))
    return results, plates


def assert_dinner_plate_stacks(result: list[int | None], expected: list[int | None]) -> bool:
    assert result == expected
    return True
