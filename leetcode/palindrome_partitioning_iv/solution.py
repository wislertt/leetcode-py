class Solution:
    # Manacher radii give O(1) palindrome checks, then try every pair of cuts
    # Time: O(n^2)
    # Space: O(n)
    def check_partitioning(self, s: str) -> bool:
        n = len(s)
        # radius[i + j] >= j - i exactly when s[i:j] is a palindrome
        radius = self._palindrome_radii("#" + "#".join(s) + "#")
        heads = [i for i in range(1, n - 1) if radius[i] >= i]
        tails = [j for j in range(2, n) if radius[j + n] >= n - j]
        return any(i < j and radius[i + j] >= j - i for i in heads for j in tails)

    def _palindrome_radii(self, text: str) -> list[int]:
        radius = [0] * len(text)
        center = right = 0
        for i in range(len(text)):
            if i < right:
                radius[i] = min(right - i, radius[2 * center - i])
            low, high = i - radius[i] - 1, i + radius[i] + 1
            while low >= 0 and high < len(text) and text[low] == text[high]:
                radius[i] += 1
                low -= 1
                high += 1
            if i + radius[i] > right:
                center, right = i, i + radius[i]
        return radius
