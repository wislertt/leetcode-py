class Solution:
    # Time: O(n + m) for n = len(sequence), m = len(word)
    # Space: O(n + m)
    def max_repeating(self, sequence: str, word: str) -> int:
        size = len(word)
        failure = [0] * size
        matched = 0
        for i in range(1, size):
            while matched and word[i] != word[matched]:
                matched = failure[matched - 1]
            if word[i] == word[matched]:
                matched += 1
            failure[i] = matched

        # repeats[i] counts back-to-back copies of word ending just before index i
        repeats = [0] * (len(sequence) + 1)
        matched = 0
        for end, char in enumerate(sequence, start=1):
            while matched and char != word[matched]:
                matched = failure[matched - 1]
            if char == word[matched]:
                matched += 1
            if matched == size:
                repeats[end] = repeats[end - size] + 1
                matched = failure[matched - 1]
        return max(repeats)
