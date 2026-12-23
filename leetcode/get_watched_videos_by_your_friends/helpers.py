def run_watched_videos_by_friends(
    solution_class: type,
    watched_videos: list[list[str]],
    friends: list[list[int]],
    id: int,
    level: int,
):
    implementation = solution_class()
    return implementation.watched_videos_by_friends(watched_videos, friends, id, level)


def assert_watched_videos_by_friends(result: list[str], expected: list[str]) -> bool:
    assert result == expected
    return True
