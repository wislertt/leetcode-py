def run_invalid_transactions(solution_class: type, transactions: list[str]):
    implementation = solution_class()
    return implementation.invalid_transactions(transactions)


def assert_invalid_transactions(result: list[str], expected: list[str]) -> bool:
    assert sorted(result) == sorted(expected)
    return True
