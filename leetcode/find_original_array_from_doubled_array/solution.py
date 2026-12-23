from collections import Counter


class Solution:
    # Time: O(n + u log u), u = distinct values
    # Space: O(n)
    def find_original_array(self, changed: list[int]) -> list[int]:
        count = Counter(changed)
        original: list[int] = []
        for value in sorted(count):
            need = count[value]
            if value == 0:
                if need % 2:
                    return []
                need //= 2
            elif count[2 * value] < need:
                return []
            else:
                count[2 * value] -= need
            original.extend([value] * need)
        return original
