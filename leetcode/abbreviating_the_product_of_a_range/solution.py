class Solution:
    # Time: O(n log m) for n = right - left + 1 factors up to m = right
    # Space: O(1)
    def abbreviate_product(self, left: int, right: int) -> str:
        twos = fives = 0
        for value in range(left, right + 1):
            rest = value
            while rest % 2 == 0:
                rest //= 2
                twos += 1
            while rest % 5 == 0:
                rest //= 5
                fives += 1

        zeros = min(twos, fives)
        twos_to_drop = fives_to_drop = zeros
        prefix = suffix = 1
        abbreviated = False
        for value in range(left, right + 1):
            # Twenty leading digits keep the truncation error far below the first five
            prefix *= value
            while prefix >= 10**20:
                prefix //= 10

            rest = value
            while twos_to_drop and rest % 2 == 0:
                rest //= 2
                twos_to_drop -= 1
            while fives_to_drop and rest % 5 == 0:
                rest //= 5
                fives_to_drop -= 1
            suffix *= rest
            if suffix >= 10**10:
                abbreviated = True
                suffix %= 10**10

        if abbreviated:
            return f"{str(prefix)[:5]}...{suffix % 10**5:05d}e{zeros}"
        return f"{suffix}e{zeros}"
