class Solution:
    # Time: O(n + q), n = len(s), q = len(queries)
    # Space: O(n + q), O(n) for the tables and O(q) for the answer
    def plates_between_candles(self, s: str, queries: list[list[int]]) -> list[int]:
        plates_before: list[int] = []
        candle_at_or_before: list[int] = []
        plates = 0
        last = -1
        for i, char in enumerate(s):
            plates_before.append(plates)
            if char == "|":
                last = i
            else:
                plates += 1
            candle_at_or_before.append(last)

        candle_at_or_after = [len(s)] * len(s)
        nearest = len(s)
        for i in range(len(s) - 1, -1, -1):
            if s[i] == "|":
                nearest = i
            candle_at_or_after[i] = nearest

        answer: list[int] = []
        for left, right in queries:
            first = candle_at_or_after[left]
            end = candle_at_or_before[right]
            answer.append(plates_before[end] - plates_before[first] if first < end else 0)
        return answer
