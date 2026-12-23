class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def earliest_full_bloom(self, plant_time: list[int], grow_time: list[int]) -> int:
        planted = bloom = 0
        # Longest growth first, so long growths overlap the remaining planting
        for grow, plant in sorted(zip(grow_time, plant_time, strict=True), reverse=True):
            planted += plant
            bloom = max(bloom, planted + grow)
        return bloom
