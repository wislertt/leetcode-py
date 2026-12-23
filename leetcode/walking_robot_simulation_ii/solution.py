class Robot:
    # Time: O(1)
    # Space: O(1)
    def __init__(self, width: int, height: int) -> None:
        # the robot only ever walks the border, so one offset along it is the whole state
        self.right = width - 1
        self.top = height - 1
        self.perimeter = 2 * (self.right + self.top)
        self.offset = 0
        self.moved = False

    # Time: O(1)
    # Space: O(1)
    def step(self, num: int) -> None:
        self.moved = True
        self.offset = (self.offset + num) % self.perimeter

    # Time: O(1)
    # Space: O(1)
    def get_pos(self) -> list[int]:
        right, top, offset = self.right, self.top, self.offset
        if offset <= right:
            return [offset, 0]
        if offset <= right + top:
            return [right, offset - right]
        if offset <= 2 * right + top:
            return [2 * right + top - offset, top]
        return [0, self.perimeter - offset]

    # Time: O(1)
    # Space: O(1)
    def get_dir(self) -> str:
        if not self.moved:
            return "East"
        # a corner keeps the direction of the side just walked, so (0, 0) is reached facing South
        if self.offset == 0:
            return "South"
        if self.offset <= self.right:
            return "East"
        if self.offset <= self.right + self.top:
            return "North"
        if self.offset <= 2 * self.right + self.top:
            return "West"
        return "South"
