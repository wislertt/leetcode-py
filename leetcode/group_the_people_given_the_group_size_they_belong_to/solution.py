class Solution:
    # Time: O(n)
    # Space: O(n)
    def group_the_people(self, group_sizes: list[int]) -> list[list[int]]:
        pending: dict[int, list[int]] = {}
        groups: list[list[int]] = []
        for person, size in enumerate(group_sizes):
            group = pending.setdefault(size, [])
            group.append(person)
            if len(group) == size:
                groups.append(pending.pop(size))
        return groups
