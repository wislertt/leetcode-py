class Solution:
    # Time: O(n)
    # Space: O(1)
    def minimum_refill(self, plants: list[int], capacity_a: int, capacity_b: int) -> int:
        left, right = 0, len(plants) - 1
        water_a, water_b = capacity_a, capacity_b
        refills = 0

        while left < right:
            if water_a < plants[left]:
                refills += 1
                water_a = capacity_a
            if water_b < plants[right]:
                refills += 1
                water_b = capacity_b
            water_a -= plants[left]
            water_b -= plants[right]
            left += 1
            right -= 1

        if left == right and max(water_a, water_b) < plants[left]:
            refills += 1

        return refills
