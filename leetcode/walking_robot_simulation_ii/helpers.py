def run_robot(solution_class: type, operations: list[str], inputs: list[list[int]]):
    robot = None
    results: list[list[int] | str | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "Robot":
            robot = solution_class(*args)
            results.append(None)
        elif op == "step" and robot is not None:
            robot.step(*args)
            results.append(None)
        elif op == "getPos" and robot is not None:
            results.append(robot.get_pos())
        elif op == "getDir" and robot is not None:
            results.append(robot.get_dir())
    return results, robot


def assert_robot(
    result: list[list[int] | str | None], expected: list[list[int] | str | None]
) -> bool:
    assert result == expected
    return True
