def run_fancy(solution_class: type, operations: list[str], inputs: list[list[int]]):
    fancy = None
    results: list[int | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "Fancy":
            fancy = solution_class()
            results.append(None)
        elif op == "append" and fancy is not None:
            fancy.append(args[0])
            results.append(None)
        elif op == "add_all" and fancy is not None:
            fancy.add_all(args[0])
            results.append(None)
        elif op == "mult_all" and fancy is not None:
            fancy.mult_all(args[0])
            results.append(None)
        elif op == "get_index" and fancy is not None:
            results.append(fancy.get_index(args[0]))
    return results, fancy


def assert_fancy(result: list[int | None], expected: list[int | None]) -> bool:
    assert result == expected
    return True
