class Solution:
    # n = number of words, m = longest length, u = distinct letters (at most 10)
    # Time: O(n * m * 10! / (10 - u)!)
    # Space: O(n * m + u)
    def is_solvable(self, words: list[str], result: str) -> bool:
        if max(len(word) for word in words) > len(result):
            return False

        columns = [[word[-1 - i] for word in words if i < len(word)] for i in range(len(result))]
        totals = result[::-1]
        leading = {word[0] for word in (*words, result) if len(word) > 1}
        digits: dict[str, int] = {}
        used: set[int] = set()

        def assign(letter: str, digit: int, col: int, row: int, balance: int) -> bool:
            if digit in used or (digit == 0 and letter in leading):
                return False
            digits[letter] = digit
            used.add(digit)
            found = solve(col, row, balance)
            del digits[letter]
            used.remove(digit)
            return found

        def solve(col: int, row: int, balance: int) -> bool:
            if col == len(columns):
                return balance == 0
            addends = columns[col]
            if row < len(addends):
                letter = addends[row]
                if letter in digits:
                    return solve(col, row + 1, balance + digits[letter])
                return any(assign(letter, d, col, row + 1, balance + d) for d in range(10))
            carry, digit = divmod(balance, 10)
            letter = totals[col]
            if letter in digits:
                return digits[letter] == digit and solve(col + 1, 0, carry)
            return assign(letter, digit, col + 1, 0, carry)

        return solve(0, 0, 0)
