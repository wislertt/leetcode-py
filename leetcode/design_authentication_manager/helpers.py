def run_authentication_manager(
    solution_class: type, operations: list[str], inputs: list[list[str | int]]
):
    manager = None
    results: list[int | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "AuthenticationManager":
            manager = solution_class(int(args[0]))
            results.append(None)
        elif op == "generate" and manager is not None:
            manager.generate(str(args[0]), int(args[1]))
            results.append(None)
        elif op == "renew" and manager is not None:
            manager.renew(str(args[0]), int(args[1]))
            results.append(None)
        elif op == "countUnexpiredTokens" and manager is not None:
            results.append(manager.count_unexpired_tokens(int(args[0])))
    return results, manager


def assert_authentication_manager(result: list[int | None], expected: list[int | None]) -> bool:
    assert result == expected
    return True
