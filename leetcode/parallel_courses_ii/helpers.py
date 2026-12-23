def run_min_number_of_semesters(solution_class: type, n: int, relations: list[list[int]], k: int):
    implementation = solution_class()
    return implementation.min_number_of_semesters(n, relations, k)


def assert_min_number_of_semesters(result: int, expected: int) -> bool:
    assert result == expected
    return True
