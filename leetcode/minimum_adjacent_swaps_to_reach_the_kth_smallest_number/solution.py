class Solution:
    # Time: O(n * k + n log n)
    # Space: O(n)
    def get_min_swaps(self, num: str, k: int) -> int:
        target = list(num)
        for _ in range(k):
            self._next_permutation(target)

        # Equal digits keep their relative order, so each digit's target slot is fixed
        slots: dict[str, list[int]] = {}
        for index in range(len(target) - 1, -1, -1):
            slots.setdefault(target[index], []).append(index)

        # Swaps equal the inversions among the target slots, counted with a Fenwick tree
        tree = [0] * (len(num) + 1)
        swaps = 0
        for seen, digit in enumerate(num):
            position = slots[digit].pop() + 1
            not_greater = 0
            i = position
            while i > 0:
                not_greater += tree[i]
                i &= i - 1
            swaps += seen - not_greater
            i = position
            while i < len(tree):
                tree[i] += 1
                i += i & -i
        return swaps

    def _next_permutation(self, digits: list[str]) -> None:
        pivot = len(digits) - 2
        while digits[pivot] >= digits[pivot + 1]:
            pivot -= 1
        successor = len(digits) - 1
        while digits[successor] <= digits[pivot]:
            successor -= 1
        digits[pivot], digits[successor] = digits[successor], digits[pivot]
        digits[pivot + 1 :] = digits[:pivot:-1]
