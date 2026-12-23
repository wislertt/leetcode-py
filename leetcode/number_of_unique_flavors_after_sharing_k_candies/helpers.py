def run_share_candies(solution_class: type, candies: list[int], k: int):
    implementation = solution_class()
    return implementation.share_candies(candies, k)


def assert_share_candies(result: int, expected: int) -> bool:
    assert result == expected
    return True
