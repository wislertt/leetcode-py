import itertools


class Solution:
    # Time: O(n^2), islice skipping and one trie step per substring are O(n^2) in total
    # Space: O(n^2) for the trie nodes and the set of balanced ones
    def equal_digit_frequency(self, s: str) -> int:
        digits = [int(ch) for ch in s]
        children: dict[int, int] = {}  # parent_node * 10 + digit -> child node
        balanced: set[int] = set()
        for start in range(len(digits)):
            counts = [0] * 10
            node = distinct = highest = 0
            for length, digit in enumerate(itertools.islice(digits, start, None), 1):
                node = children.setdefault(node * 10 + digit, len(children) + 1)
                if counts[digit] == 0:
                    distinct += 1
                counts[digit] += 1
                highest = max(highest, counts[digit])
                if highest * distinct == length:
                    balanced.add(node)
        return len(balanced)
