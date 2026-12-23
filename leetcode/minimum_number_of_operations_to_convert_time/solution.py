class Solution:
    # Time: O(1), the inputs have a fixed length and there are four step sizes
    # Space: O(1)
    def convert_time(self, current: str, correct: str) -> int:
        current_hours, current_minutes = map(int, current.split(":"))
        correct_hours, correct_minutes = map(int, correct.split(":"))
        remaining = (correct_hours - current_hours) * 60 + correct_minutes - current_minutes
        operations = 0
        # Each step divides the next larger one, so greedy is optimal
        for step in (60, 15, 5, 1):
            count, remaining = divmod(remaining, step)
            operations += count
        return operations
