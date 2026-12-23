class Solution:
    # Time: O(1)
    # Space: O(1)
    def maximum_time(self, time: str) -> str:
        h1, h2, _, m1, m2 = time
        if h1 == "?":
            h1 = "2" if h2 == "?" or h2 <= "3" else "1"
        if h2 == "?":
            h2 = "3" if h1 == "2" else "9"
        if m1 == "?":
            m1 = "5"
        if m2 == "?":
            m2 = "9"
        return f"{h1}{h2}:{m1}{m2}"
