class Solution:
    # Time: O(m + n)
    # Space: O(1), at most 26 letters in each map
    def count_quadruples(self, first_string: str, second_string: str) -> int:
        # A single shared letter always beats a longer substring, which has larger j and smaller a
        first_index: dict[str, int] = {}
        for i, char in enumerate(first_string):
            first_index.setdefault(char, i)
        last_index = {char: i for i, char in enumerate(second_string)}

        differences = [i - last_index[c] for c, i in first_index.items() if c in last_index]
        return differences.count(min(differences)) if differences else 0
