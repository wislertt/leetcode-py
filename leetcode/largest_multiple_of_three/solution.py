class Solution:
    # Time: O(n)
    # Space: O(n)
    def largest_multiple_of_three(self, digits: list[int]) -> str:
        counts = [0] * 10
        for digit in digits:
            counts[digit] += 1

        remainder = sum(digits) % 3
        if remainder:
            # drop one digit of the same remainder, else two of the other remainder
            single = next((d for d in range(remainder, 10, 3) if counts[d]), None)
            if single is not None:
                counts[single] -= 1
            else:
                for _ in range(2):
                    pair_digit = next(d for d in range(3 - remainder, 10, 3) if counts[d])
                    counts[pair_digit] -= 1

        result = "".join(str(d) * counts[d] for d in range(9, -1, -1))
        return "0" if result.startswith("0") else result
