class Solution:
    # Time: O(total length of queries)
    # Space: O(1) beyond the output
    def camel_match(self, queries: list[str], pattern: str) -> list[bool]:
        def matches(query: str) -> bool:
            matched = 0
            for char in query:
                if matched < len(pattern) and char == pattern[matched]:
                    matched += 1
                elif char.isupper():
                    return False
            return matched == len(pattern)

        return [matches(query) for query in queries]
