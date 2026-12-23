class Solution:
    # Time: O(n * m) for n lists of at most m names, each name at most 20 letters
    # Space: O(n * m)
    def find_smallest_region(self, regions: list[list[str]], region1: str, region2: str) -> str:
        parent = {child: group[0] for group in regions for child in group[1:]}
        ancestors = {region1}
        while region1 in parent:
            region1 = parent[region1]
            ancestors.add(region1)
        while region2 not in ancestors:
            region2 = parent[region2]
        return region2
