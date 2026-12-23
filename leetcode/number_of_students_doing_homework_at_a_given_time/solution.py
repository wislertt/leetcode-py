class Solution:
    # Time: O(n)
    # Space: O(1)
    def busy_student(self, start_time: list[int], end_time: list[int], query_time: int) -> int:
        return sum(
            start <= query_time <= end for start, end in zip(start_time, end_time, strict=True)
        )
