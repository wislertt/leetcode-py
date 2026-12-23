def run_alphabet_board_path(solution_class: type, target: str):
    implementation = solution_class()
    return implementation.alphabet_board_path(target)


def assert_alphabet_board_path(result: str, target: str, expected: str) -> bool:
    # Any shortest path is accepted, so replay the moves instead of comparing strings
    board = ["abcde", "fghij", "klmno", "pqrst", "uvwxy", "z"]
    steps = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
    row, col = 0, 0
    spelled = ""
    for move in result:
        if move == "!":
            spelled += board[row][col]
            continue
        row, col = row + steps[move][0], col + steps[move][1]
        assert 0 <= row < len(board), f"{move} leaves the board"
        assert 0 <= col < len(board[row]), f"{move} leaves the board"
    assert spelled == target
    assert len(result) == len(expected)
    return True
