class Solution:
    # Time: O(q), where q = len(queries), including building the output
    # Space: O(q) for the output, O(1) extra
    def element_in_nums(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        n = len(nums)
        answers: list[int] = []
        for time, index in queries:
            phase = time % (2 * n)
            if phase < n:
                # Removing: the first `phase` elements are gone
                answers.append(nums[phase + index] if phase + index < n else -1)
            else:
                # Restoring: the first `phase - n` elements are back
                answers.append(nums[index] if index < phase - n else -1)
        return answers
