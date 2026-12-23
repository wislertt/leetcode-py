class Solution:
    # Time: O(n)
    # Space: O(1)
    def slowest_key(self, release_times: list[int], keys_pressed: str) -> str:
        previous = 0
        longest = (0, "")
        for release_time, key in zip(release_times, keys_pressed, strict=True):
            longest = max(longest, (release_time - previous, key))
            previous = release_time
        return longest[1]
