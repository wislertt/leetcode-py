def run_kth_smallest_path(solution_class: type, destination: list[int], k: int):
    implementation = solution_class()
    return implementation.kth_smallest_path(destination, k)


def assert_kth_smallest_path(result: str, expected: str) -> bool:
    assert result == expected
    return True
