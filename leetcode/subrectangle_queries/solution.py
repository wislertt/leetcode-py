class SubrectangleQueries:
    # Time: O(1)
    # Space: O(U) for U updates, the rectangle is referenced and never changed
    def __init__(self, rectangle: list[list[int]]) -> None:
        self.rectangle = rectangle
        self.updates: list[tuple[int, int, int, int, int]] = []

    # Time: O(1) amortized
    # Space: O(1)
    def update_subrectangle(
        self, row1: int, col1: int, row2: int, col2: int, new_value: int
    ) -> None:
        self.updates.append((row1, col1, row2, col2, new_value))

    # Time: O(U)
    # Space: O(1)
    def get_value(self, row: int, col: int) -> int:
        for row1, col1, row2, col2, value in reversed(self.updates):
            if row1 <= row <= row2 and col1 <= col <= col2:
                return value
        return self.rectangle[row][col]
