def run_throne_inheritance(
    solution_class: type, operations: list[str], inputs: list[list[str | None]]
):
    throne = None
    results: list[list[str] | None] = []
    for operation, raw_args in zip(operations, inputs, strict=True):
        args = [arg for arg in raw_args if arg is not None]
        if operation == "ThroneInheritance":
            throne = solution_class(args[0])
            results.append(None)
        elif operation == "birth" and throne is not None:
            throne.birth(args[0], args[1])
            results.append(None)
        elif operation == "death" and throne is not None:
            throne.death(args[0])
            results.append(None)
        elif operation == "getInheritanceOrder" and throne is not None:
            results.append(throne.get_inheritance_order())
    return results, throne


def assert_throne_inheritance(
    result: list[list[str] | None], expected: list[list[str] | None]
) -> bool:
    assert result == expected
    return True
