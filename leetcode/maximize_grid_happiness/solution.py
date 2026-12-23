from functools import cache


class Solution:
    # Time: O(m * n * 3^min(m, n) * (introverts_count + 1) * (extroverts_count + 1))
    # Space: O(m * n * 3^min(m, n) * (introverts_count + 1) * (extroverts_count + 1))
    def get_max_grid_happiness(
        self, m: int, n: int, introverts_count: int, extroverts_count: int
    ) -> int:
        # Cell digits: 0 empty, 1 introvert, 2 extrovert
        base = (0, 120, 40)
        delta = (0, -30, 20)
        width = min(m, n)
        cells = m * n
        top = 3 ** (width - 1)

        @cache
        def best(pos: int, mask: int, introverts: int, extroverts: int) -> int:
            if pos == cells:
                return 0

            # mask holds the last `width` cells in base 3, the newest in the lowest digit
            up = mask // top
            left = mask % 3 if pos % width else 0
            shifted = mask % top * 3
            result = best(pos + 1, shifted, introverts, extroverts)

            for person, remaining in ((1, introverts), (2, extroverts)):
                if not remaining:
                    continue
                gain = base[person]
                for neighbor in (up, left):
                    if neighbor:
                        gain += delta[person] + delta[neighbor]
                rest = best(
                    pos + 1,
                    shifted + person,
                    introverts - (person == 1),
                    extroverts - (person == 2),
                )
                result = max(result, gain + rest)
            return result

        return best(0, 0, introverts_count, extroverts_count)
