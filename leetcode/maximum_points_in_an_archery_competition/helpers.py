def run_maximum_bob_points(solution_class: type, num_arrows: int, alice_arrows: list[int]):
    implementation = solution_class()
    return implementation.maximum_bob_points(num_arrows, alice_arrows)


def assert_maximum_bob_points(
    result: list[int], num_arrows: int, alice_arrows: list[int], expected: list[int]
) -> bool:
    assert len(result) == len(alice_arrows)
    assert min(result) >= 0
    assert sum(result) == num_arrows
    pairs = zip(result, alice_arrows, strict=True)
    points = sum(k for k, (bob, alice) in enumerate(pairs) if bob > alice)
    pairs = zip(expected, alice_arrows, strict=True)
    best = sum(k for k, (bob, alice) in enumerate(pairs) if bob > alice)
    assert points == best
    return True
