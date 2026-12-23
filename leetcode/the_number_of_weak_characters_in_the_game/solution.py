class Solution:
    # Time: O(n + a), a = largest attack
    # Space: O(a)
    def number_of_weak_characters(self, properties: list[list[int]]) -> int:
        top = max(attack for attack, _ in properties)
        # best[a] ends as the largest defense among characters with attack >= a
        best = [0] * (top + 2)
        for attack, defense in properties:
            best[attack] = max(best[attack], defense)
        for attack in range(top, 0, -1):
            best[attack] = max(best[attack], best[attack + 1])

        return sum(defense < best[attack + 1] for attack, defense in properties)
