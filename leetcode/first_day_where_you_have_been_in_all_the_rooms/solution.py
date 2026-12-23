class Solution:
    # Time: O(n)
    # Space: O(n)
    def first_day_been_in_all_rooms(self, next_visit: list[int]) -> int:
        mod = 1_000_000_007
        first_day = [0] * len(next_visit)
        for room in range(1, len(next_visit)):
            previous = first_day[room - 1]
            # odd visit on arrival, go back and replay, then one even visit moves forward
            first_day[room] = (2 * previous - first_day[next_visit[room - 1]] + 2) % mod
        return first_day[-1]
