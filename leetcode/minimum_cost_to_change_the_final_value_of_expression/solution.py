class Solution:
    # Time: O(n)
    # Space: O(n)
    def min_operations_to_flip(self, expression: str) -> int:
        # each value is (cost to make it 0, cost to make it 1)
        stack: list[tuple[tuple[int, int] | None, str]] = []
        left: tuple[int, int] | None = None
        operator = ""

        for char in expression:
            if char == "(":
                stack.append((left, operator))
                left = None
            elif char in "&|":
                operator = char
            else:
                if char == ")":
                    value = left
                    left, operator = stack.pop()
                else:
                    value = (1, 0) if char == "1" else (0, 1)
                assert value is not None
                left = value if left is None else self._combine(left, operator, value)

        assert left is not None
        # one of the two costs is 0, the other is the cost of the flip
        return max(left)

    def _combine(
        self, first: tuple[int, int], operator: str, second: tuple[int, int]
    ) -> tuple[int, int]:
        first_zero, first_one = first
        second_zero, second_one = second
        if operator == "&":
            to_zero = min(first_zero, second_zero)
            to_one = min(first_one + second_one, 1 + min(first_one, second_one))
        else:
            to_zero = min(first_zero + second_zero, 1 + min(first_zero, second_zero))
            to_one = min(first_one, second_one)
        return to_zero, to_one
