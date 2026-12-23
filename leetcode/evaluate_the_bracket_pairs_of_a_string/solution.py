class Solution:
    # Time: O(n + k) for n characters in s and k pairs, keys and values being at most 10 long
    # Space: O(n + k) for the lookup table and the output
    def evaluate(self, s: str, knowledge: list[list[str]]) -> str:
        table = dict(knowledge)
        head, *chunks = s.split("(")
        parts = [head]
        for chunk in chunks:
            key, _, tail = chunk.partition(")")
            parts.extend((table.get(key, "?"), tail))
        return "".join(parts)
