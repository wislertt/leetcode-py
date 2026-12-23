class Solution:
    # Time: O(V + E)
    # Space: O(V + E)
    def sort_items(
        self, n: int, m: int, group: list[int], before_items: list[list[int]]
    ) -> list[int]:
        # Each ungrouped item becomes a group of its own, numbered from m
        group_of = [m + item if g == -1 else g for item, g in enumerate(group)]
        item_after: list[list[int]] = [[] for _ in range(n)]
        group_after: list[list[int]] = [[] for _ in range(m + n)]
        for item, previous in enumerate(before_items):
            for other in previous:
                item_after[other].append(item)
                if group_of[other] != group_of[item]:
                    group_after[group_of[other]].append(group_of[item])

        item_order = self._topological_order(item_after)
        group_order = self._topological_order(group_after)
        if len(item_order) < n or len(group_order) < m + n:
            return []

        members: list[list[int]] = [[] for _ in range(m + n)]
        for item in item_order:
            members[group_of[item]].append(item)
        return [item for g in group_order for item in members[g]]

    @staticmethod
    def _topological_order(after: list[list[int]]) -> list[int]:
        pending = [0] * len(after)
        for targets in after:
            for target in targets:
                pending[target] += 1
        order = [node for node, count in enumerate(pending) if count == 0]
        # The loop also visits the nodes it appends, so order doubles as the queue
        for node in order:
            for target in after[node]:
                pending[target] -= 1
                if pending[target] == 0:
                    order.append(target)
        return order
