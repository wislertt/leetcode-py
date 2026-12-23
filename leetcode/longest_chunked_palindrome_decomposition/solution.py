class Solution:
    # Greedy with a rolling hash: always cut the shortest matching outer pair
    # Time: O(n) expected, a slice comparison runs only when the two hashes match
    # Space: O(n) for the compared slices
    def longest_decomposition(self, text: str) -> int:
        base, mod = 131, (1 << 61) - 1
        n = len(text)
        count = start = 0
        left_hash = right_hash = 0
        power = 1

        for i in range(n // 2):
            j = n - 1 - i
            left_hash = (left_hash * base + ord(text[i])) % mod
            right_hash = (ord(text[j]) * power + right_hash) % mod
            power = power * base % mod

            if left_hash == right_hash and text[start : i + 1] == text[j : n - start]:
                count += 2
                start = i + 1
                left_hash = right_hash = 0
                power = 1

        return count + (2 * start < n)
