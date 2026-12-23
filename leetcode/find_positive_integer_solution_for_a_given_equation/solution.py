class CustomFunction:
    def f(self, x: int, y: int) -> int:
        raise NotImplementedError


class Solution:
    # Time: O(z) - f(x, y) >= x + y - 1, so x and y never exceed z
    # Space: O(z) for the returned pairs
    def find_solution(self, customfunction: CustomFunction, z: int) -> list[list[int]]:
        result: list[list[int]] = []
        x, y = 1, z
        while x <= z and y >= 1:
            value = customfunction.f(x, y)
            if value < z:
                x += 1
            elif value > z:
                y -= 1
            else:
                result.append([x, y])
                x += 1
                y -= 1
        return result
