class Solution:
    # Time: O(n)
    # Space: O(n)
    def smallest_missing_value_subtree(self, parents: list[int], nums: list[int]) -> list[int]:
        n = len(parents)
        ans = [1] * n
        if 1 not in nums:
            return ans
        children: list[list[int]] = [[] for _ in range(n)]
        for node in range(1, n):
            children[parents[node]].append(node)
        # Only ancestors of the node holding value 1 can have an answer above 1.
        seen: set[int] = set()
        missing = 1
        node, done = nums.index(1), -1
        while node != -1:
            stack = [node]
            while stack:
                current = stack.pop()
                seen.add(nums[current])
                stack.extend(child for child in children[current] if child != done)
            while missing in seen:
                missing += 1
            ans[node] = missing
            node, done = parents[node], node
        return ans
