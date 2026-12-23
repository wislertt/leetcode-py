from math import isqrt


class Solution:
    # Time: O(num_people)
    # Space: O(num_people)
    def distribute_candies(self, candies: int, num_people: int) -> list[int]:
        full_gifts = (isqrt(8 * candies + 1) - 1) // 2
        leftover = candies - full_gifts * (full_gifts + 1) // 2
        rounds, extra = divmod(full_gifts, num_people)

        result = []
        for i in range(num_people):
            total = rounds * (i + 1) + num_people * rounds * (rounds - 1) // 2
            if i < extra:
                total += rounds * num_people + i + 1
            elif i == extra:
                total += leftover
            result.append(total)
        return result
