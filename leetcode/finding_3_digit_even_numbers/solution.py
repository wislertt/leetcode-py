class Solution:
    # Time: O(n), one pass to count digits, then a fixed 450 candidates
    # Space: O(1), at most 10 digit counts and 450 results
    def find_even_numbers(self, digits: list[int]) -> list[int]:
        counts = [0] * 10
        for digit in digits:
            counts[digit] += 1

        result: list[int] = []
        for number in range(100, 1000, 2):
            need = (number // 100, number // 10 % 10, number % 10)
            if all(need.count(digit) <= counts[digit] for digit in need):
                result.append(number)
        return result
