class Solution:
    # Time: O(n + m) where m = len(bookings)
    # Space: O(n)
    def corp_flight_bookings(self, bookings: list[list[int]], n: int) -> list[int]:
        delta = [0] * (n + 1)
        for first, last, seats in bookings:
            delta[first - 1] += seats
            delta[last] -= seats

        answer: list[int] = []
        reserved = 0
        for change in delta[:n]:
            reserved += change
            answer.append(reserved)
        return answer
