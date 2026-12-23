def run_minimum_time_required(solution_class: type, jobs: list[int], k: int):
    implementation = solution_class()
    return implementation.minimum_time_required(jobs, k)


def assert_minimum_time_required(result: int, expected: int) -> bool:
    assert result == expected
    return True
