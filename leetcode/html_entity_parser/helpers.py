def run_entity_parser(solution_class: type, text: str):
    implementation = solution_class()
    return implementation.entity_parser(text)


def assert_entity_parser(result: str, expected: str) -> bool:
    assert result == expected
    return True
