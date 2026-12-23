class Solution:
    # Time: O(n)
    # Space: O(1)
    def max_consecutive_answers(self, answer_key: str, k: int) -> int:
        counts = {"T": 0, "F": 0}
        left = 0
        for answer in answer_key:
            counts[answer] += 1
            # The window never shrinks: it only needs to grow when a longer one is valid.
            if min(counts.values()) > k:
                counts[answer_key[left]] -= 1
                left += 1
        return len(answer_key) - left
