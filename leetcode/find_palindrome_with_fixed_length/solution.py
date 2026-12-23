class Solution:
    # Time: O(n * d), n = len(queries), d = int_length
    # Space: O(n * d) for the output digits
    def kth_palindrome(self, queries: list[int], int_length: int) -> list[int]:
        half_length = (int_length + 1) // 2
        first_half = 10 ** (half_length - 1)
        count = 9 * first_half
        answer: list[int] = []
        for query in queries:
            if query > count:
                answer.append(-1)
                continue
            half = str(first_half + query - 1)
            answer.append(int(half + half[: int_length // 2][::-1]))
        return answer
