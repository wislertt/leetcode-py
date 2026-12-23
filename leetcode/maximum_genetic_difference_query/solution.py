class Solution:
    # n = len(parents), q = len(queries), m = the largest node number or query value
    # Time: O((n + q) * log(m) + m)
    # Space: O(n + q + m)
    def max_genetic_difference(self, parents: list[int], queries: list[list[int]]) -> list[int]:
        bits = max(len(parents) - 1, max(val for _, val in queries)).bit_length()
        leaf_base = 1 << bits
        # binary trie in heap layout: count[i] is how many path values pass through node i
        count = [0] * (2 * leaf_base)
        children: list[list[int]] = [[] for _ in parents]
        root = 0
        for node, parent in enumerate(parents):
            if parent == -1:
                root = node
            else:
                children[parent].append(node)
        pending: list[list[tuple[int, int]]] = [[] for _ in parents]
        for index, (node, val) in enumerate(queries):
            pending[node].append((index, val))

        answers = [0] * len(queries)
        # iterative DFS: ~node marks the exit of a node
        stack = [root]
        while stack:
            node = stack.pop()
            entering = node >= 0
            if not entering:
                node = ~node
            slot = leaf_base + node
            while slot:
                count[slot] += 1 if entering else -1
                slot >>= 1
            if not entering:
                continue
            for index, val in pending[node]:
                slot = 1
                for bit in range(bits - 1, -1, -1):
                    slot = 2 * slot + (((val >> bit) & 1) ^ 1)
                    if not count[slot]:
                        slot ^= 1
                answers[index] = (slot - leaf_base) ^ val
            stack.append(~node)
            stack.extend(children[node])
        return answers
