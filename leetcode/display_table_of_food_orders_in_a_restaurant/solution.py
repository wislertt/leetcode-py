from collections import Counter, defaultdict


class Solution:
    # Time: O(n + f log f + t log t + t * f) for n orders, f foods, t tables
    # Space: O(t * f)
    def display_table(self, orders: list[list[str]]) -> list[list[str]]:
        tables: defaultdict[int, Counter[str]] = defaultdict(Counter)
        foods: set[str] = set()
        for _, table, food in orders:
            tables[int(table)][food] += 1
            foods.add(food)

        menu = sorted(foods)
        rows = [["Table", *menu]]
        rows.extend(
            [str(table), *(str(tables[table][food]) for food in menu)] for table in sorted(tables)
        )
        return rows
