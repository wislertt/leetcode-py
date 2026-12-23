def run_alert_names(solution_class: type, key_name: list[str], key_time: list[str]):
    implementation = solution_class()
    return implementation.alert_names(key_name, key_time)


def assert_alert_names(result: list[str], expected: list[str]) -> bool:
    assert result == expected
    return True
