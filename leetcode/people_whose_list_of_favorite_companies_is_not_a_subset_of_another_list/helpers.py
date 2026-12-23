def run_people_indexes(solution_class: type, favorite_companies: list[list[str]]):
    implementation = solution_class()
    return implementation.people_indexes(favorite_companies)


def assert_people_indexes(result: list[int], expected: list[int]) -> bool:
    assert result == expected
    return True
