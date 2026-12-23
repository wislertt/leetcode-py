class Solution:
    # Time: O(n)
    # Space: O(n)
    def min_sum_of_lengths(self, arr: list[int], target: int) -> int:
        # best[i] is the shortest target-sum window within arr[:i]
        none = len(arr) + 1
        best = [none] * (len(arr) + 1)
        answer = none
        left = total = 0
        for right, value in enumerate(arr):
            total += value
            while total > target:
                total -= arr[left]
                left += 1
            best[right + 1] = best[right]
            if total == target:
                length = right - left + 1
                answer = min(answer, length + best[left])
                best[right + 1] = min(best[right], length)
        return answer if answer < none else -1
