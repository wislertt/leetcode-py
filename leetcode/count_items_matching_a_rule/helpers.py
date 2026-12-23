def run_count_matches(solution_class: type, items: list[list[str]], rule_key: str, rule_value: str):
    implementation = solution_class()
    return implementation.count_matches(items, rule_key, rule_value)


def assert_count_matches(result: int, expected: int) -> bool:
    assert result == expected
    return True
