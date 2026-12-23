def run_video_stitching(solution_class: type, clips: list[list[int]], time: int):
    implementation = solution_class()
    return implementation.video_stitching(clips, time)


def assert_video_stitching(result: int, expected: int) -> bool:
    assert result == expected
    return True
