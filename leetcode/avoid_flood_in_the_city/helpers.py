def run_avoid_flood(solution_class: type, rains: list[int]):
    implementation = solution_class()
    return implementation.avoid_flood(rains)


def assert_avoid_flood(result: list[int], expected: list[int], rains: list[int]) -> bool:
    # Any schedule without a flood is valid, so replay it
    assert len(result) == len(expected)
    if not result:
        return True
    full: set[int] = set()
    for lake, action in zip(rains, result, strict=True):
        if lake:
            assert action == -1
            assert lake not in full
            full.add(lake)
        else:
            assert action > 0
            full.discard(action)
    return True
