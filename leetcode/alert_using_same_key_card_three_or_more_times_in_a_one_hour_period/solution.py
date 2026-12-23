from collections import defaultdict


class Solution:
    # Time: O(n log n) for n swipes, including sorting each worker's times and the names
    # Space: O(n)
    def alert_names(self, key_name: list[str], key_time: list[str]) -> list[str]:
        minutes_by_name: defaultdict[str, list[int]] = defaultdict(list)
        for name, time in zip(key_name, key_time, strict=True):
            hours, minutes = time.split(":")
            minutes_by_name[name].append(int(hours) * 60 + int(minutes))

        alerted: list[str] = []
        for name, stamps in minutes_by_name.items():
            stamps.sort()
            # Sorted, so three swipes within an hour show up two positions apart
            if any(third - first <= 60 for first, third in zip(stamps, stamps[2:], strict=False)):
                alerted.append(name)
        return sorted(alerted)
