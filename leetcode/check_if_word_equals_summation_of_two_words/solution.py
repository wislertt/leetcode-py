class Solution:
    # Time: O(a + b + c), the three word lengths
    # Space: O(1), words have at most 8 letters, so the values are machine-sized
    def is_sum_equal(self, first_word: str, second_word: str, target_word: str) -> bool:
        def value(word: str) -> int:
            number = 0
            for letter in word:
                number = number * 10 + ord(letter) - ord("a")
            return number

        return value(first_word) + value(second_word) == value(target_word)
