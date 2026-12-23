class Solution:
    # Time: O((n + m) * log(k)) where n = len(s1), m = len(base_str), k = 26 letters
    # Space: O(k + m)
    def smallest_equivalent_string(self, s1: str, s2: str, base_str: str) -> str:
        parent: dict[str, str] = {char: char for char in s1 + s2 + base_str}

        def find(char: str) -> str:
            while parent[char] != char:
                parent[char] = parent[parent[char]]
                char = parent[char]
            return char

        for char_a, char_b in zip(s1, s2, strict=True):
            root_a, root_b = find(char_a), find(char_b)
            # The smaller root wins, so each root is the smallest letter of its group
            parent[max(root_a, root_b)] = min(root_a, root_b)

        return "".join(find(char) for char in base_str)
