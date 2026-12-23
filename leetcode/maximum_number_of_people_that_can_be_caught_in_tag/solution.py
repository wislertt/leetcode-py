class Solution:
    # Time: O(n)
    # Space: O(1)
    def catch_maximum_amountof_people(self, team: list[int], dist: int) -> int:
        caught = 0
        target = 0
        for i, is_it in enumerate(team):
            if not is_it:
                continue
            while target < len(team) and (team[target] or target < i - dist):
                target += 1
            if target < len(team) and target <= i + dist:
                caught += 1
                target += 1
        return caught
