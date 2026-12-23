def run_custom_stack(solution_class: type, operations: list[str], inputs: list[list[int]]):
    stack = None
    results: list[int | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "CustomStack":
            stack = solution_class(args[0])
            results.append(None)
        elif op == "push" and stack is not None:
            stack.push(args[0])
            results.append(None)
        elif op == "pop" and stack is not None:
            results.append(stack.pop())
        elif op == "increment" and stack is not None:
            stack.increment(args[0], args[1])
            results.append(None)
    return results, stack


def assert_custom_stack(result: list[int | None], expected: list[int | None]) -> bool:
    assert result == expected
    return True
