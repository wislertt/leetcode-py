from collections import Counter, deque


class Solution:
    # h = n // k < 8 caps the answer length and the number of usable letters
    # Time: O(n * (1 + h * h!))
    # Space: O(n + h * h!)
    def longest_subsequence_repeated_k(self, s: str, k: int) -> str:
        hot = "".join(c * (count // k) for c, count in sorted(Counter(s).items()))
        letters = sorted(set(hot))
        best = ""
        queue = deque([""])
        while queue:
            prefix = queue.popleft()
            for letter in letters:
                candidate = prefix + letter
                remaining = iter(s)
                if all(char in remaining for char in candidate * k):
                    # BFS visits by length, then alphabetically, so the last hit wins
                    best = candidate
                    queue.append(candidate)
        return best
