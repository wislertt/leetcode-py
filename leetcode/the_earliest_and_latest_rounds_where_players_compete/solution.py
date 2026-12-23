from functools import cache


class Solution:
    # Time: O(n^4): O(n^2) position pairs times O(n^2) outcomes per round size, and sizes halve
    # Space: O(n^2) for the memo, as round sizes halve
    def earliest_and_latest(self, n: int, first_player: int, second_player: int) -> list[int]:
        @cache
        def rounds(size: int, first: int, second: int) -> tuple[int, int]:
            if first + second == size + 1:
                return 1, 1
            # mirror the row so that the first player is the one closer to an end
            if first + second > size + 1:
                first, second = size + 1 - second, size + 1 - first
            survivors = (size + 1) // 2
            if second <= survivors:
                reach, forced = second, 0
            else:
                reach = size + 1 - second
                # these players meet each other, so half of them always stay between the two
                forced = (size - 2 * reach + 1) // 2
            results = [
                rounds(survivors, before + 1, before + between + forced + 2)
                for before in range(first)
                for between in range(reach - first)
            ]
            return 1 + min(low for low, _ in results), 1 + max(high for _, high in results)

        return list(rounds(n, first_player, second_player))
