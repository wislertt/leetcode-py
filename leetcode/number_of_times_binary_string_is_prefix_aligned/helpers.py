def run_num_times_all_blue(solution_class: type, flips: list[int]):
    implementation = solution_class()
    return implementation.num_times_all_blue(flips)


def assert_num_times_all_blue(result: int, expected: int) -> bool:
    assert result == expected
    return True
