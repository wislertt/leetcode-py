class Solution:
    # Time: O(n^2)
    # Space: O(n)
    def minimize_result(self, expression: str) -> str:
        first, second = expression.split("+")
        # (factor outside, addend inside) for every place each parenthesis can go
        lefts = [(int(first[:i] or 1), int(first[i:]), i) for i in range(len(first))]
        rights = [(int(second[:j]), int(second[j:] or 1), j) for j in range(1, len(second) + 1)]
        best_value = -1
        best_left = best_right = 0
        for before, left, i in lefts:
            for right, after, j in rights:
                value = before * (left + right) * after
                if best_value == -1 or value < best_value:
                    best_value, best_left, best_right = value, i, j
        return (
            f"{first[:best_left]}({first[best_left:]}+{second[:best_right]}){second[best_right:]}"
        )
