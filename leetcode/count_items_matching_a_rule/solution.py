class Solution:
    # Time: O(n)
    # Space: O(1)
    def count_matches(self, items: list[list[str]], rule_key: str, rule_value: str) -> int:
        index = ("type", "color", "name").index(rule_key)
        return sum(item[index] == rule_value for item in items)
