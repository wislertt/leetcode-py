def run_slowest_key(solution_class: type, release_times: list[int], keys_pressed: str):
    implementation = solution_class()
    return implementation.slowest_key(release_times, keys_pressed)


def assert_slowest_key(result: str, expected: str) -> bool:
    assert result == expected
    return True
