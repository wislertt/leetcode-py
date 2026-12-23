class Solution:
    # Time: O(n)
    # Space: O(1)
    def watering_plants(self, plants: list[int], capacity: int) -> int:
        steps = 0
        water = capacity
        for i, need in enumerate(plants):
            if water < need:
                steps += 2 * i
                water = capacity
            water -= need
            steps += 1
        return steps
