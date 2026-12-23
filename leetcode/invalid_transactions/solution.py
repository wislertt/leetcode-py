from collections import Counter, defaultdict


class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def invalid_transactions(self, transactions: list[str]) -> list[str]:
        by_name: defaultdict[str, list[tuple[int, int, str]]] = defaultdict(list)
        invalid: set[int] = set()
        for index, transaction in enumerate(transactions):
            name, time, amount, city = transaction.split(",")
            by_name[name].append((int(time), index, city))
            if int(amount) > 1000:
                invalid.add(index)

        for entries in by_name.values():
            entries.sort()
            cities: Counter[str] = Counter()
            left = right = 0
            for time, index, city in entries:
                while right < len(entries) and entries[right][0] <= time + 60:
                    cities[entries[right][2]] += 1
                    right += 1
                while entries[left][0] < time - 60:
                    cities[entries[left][2]] -= 1
                    left += 1
                if cities[city] < right - left:
                    invalid.add(index)

        return [transactions[index] for index in sorted(invalid)]
