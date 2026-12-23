def run_friend_requests(
    solution_class: type, n: int, restrictions: list[list[int]], requests: list[list[int]]
):
    implementation = solution_class()
    return implementation.friend_requests(n, restrictions, requests)


def assert_friend_requests(result: list[bool], expected: list[bool]) -> bool:
    assert result == expected
    return True
