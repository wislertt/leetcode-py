def run_house_of_cards(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.house_of_cards(n)


def assert_house_of_cards(result: int, expected: int) -> bool:
    assert result == expected
    return True
