class Solution:
    # Time: O(n * q) for n points and q queries
    # Space: O(q) for the output
    def count_points(self, points: list[list[int]], queries: list[list[int]]) -> list[int]:
        answer: list[int] = []
        for x, y, r in queries:
            limit = r * r
            answer.append(sum((px - x) ** 2 + (py - y) ** 2 <= limit for px, py in points))
        return answer
