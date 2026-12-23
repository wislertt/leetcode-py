class Solution:
    # Time: O(n * w * n + w log w * n) where w is the most words any subexpression yields
    # Space: O(n * w * n)
    def brace_expansion_ii(self, expression: str) -> list[str]:
        stack: list[tuple[set[str], set[str]]] = []
        union: set[str] = set()
        product = {""}

        for char in expression:
            if char == "{":
                stack.append((union, product))
                union, product = set(), {""}
            elif char == ",":
                union |= product
                product = {""}
            elif char == "}":
                group = union | product
                union, prefixes = stack.pop()
                product = {prefix + word for prefix in prefixes for word in group}
            else:
                product = {word + char for word in product}

        return sorted(product)
