class Solution:
    # Time: O((n + m) * (s + c)) bit operations, s = max(target, min(base_costs)), c = largest cost
    # Space: O(s + c)
    def closest_cost(self, base_costs: list[int], topping_costs: list[int], target: int) -> int:
        # Bit c of reachable is set when cost c can be made; costs above limit are never best
        limit = max(2 * target, min(base_costs))
        mask = (1 << (limit + 1)) - 1
        reachable = 0
        for cost in base_costs:
            reachable |= (1 << cost) & mask
        for cost in topping_costs:
            for _ in range(2):
                reachable |= (reachable << cost) & mask

        below = reachable & ((1 << (target + 1)) - 1)
        above = reachable >> target
        low = below.bit_length() - 1
        if not above:
            return low
        high = target + (above & -above).bit_length() - 1
        if not below or high - target < target - low:
            return high
        return low
