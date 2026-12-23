def run_interpret(solution_class: type, command: str):
    implementation = solution_class()
    return implementation.interpret(command)


def assert_interpret(result: str, expected: str) -> bool:
    assert result == expected
    return True
