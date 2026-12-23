class Solution:
    # Time: O(n)
    # Space: O(1)
    def minimum_buckets(self, hamsters: str) -> int:
        count = 0
        bucket = -2
        for i, cell in enumerate(hamsters):
            if cell != "H" or (i > 0 and bucket == i - 1):
                continue
            # A bucket on the right can also feed the next hamster, so try it first.
            if i + 1 < len(hamsters) and hamsters[i + 1] == ".":
                bucket = i + 1
            elif i == 0 or hamsters[i - 1] != ".":
                return -1
            count += 1
        return count
