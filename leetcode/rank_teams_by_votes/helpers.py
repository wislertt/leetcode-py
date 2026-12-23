def run_rank_teams(solution_class: type, votes: list[str]):
    implementation = solution_class()
    return implementation.rank_teams(votes)


def assert_rank_teams(result: str, expected: str) -> bool:
    assert result == expected
    return True
