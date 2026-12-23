class Solution:
    # Time: O(log n), one step per decimal digit
    # Space: O(1)
    def get_no_zero_integers(self, n: int) -> list[int]:
        a = b = 0
        place = 1
        while n:
            n, digit = divmod(n, 10)
            # Borrow so that both parts get a non-zero digit
            if digit <= 1 and n:
                digit += 10
                n -= 1
            half = digit // 2
            a += (digit - half) * place
            b += half * place
            place *= 10
        return [a, b]
