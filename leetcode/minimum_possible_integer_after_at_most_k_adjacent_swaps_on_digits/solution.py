from collections import deque


class Solution:
    # Time: O(n log n), 10 digit checks of a Fenwick query for each of n output digits
    # Space: O(n)
    def min_integer(self, num: str, k: int) -> str:
        positions: list[deque[int]] = [deque() for _ in range(10)]
        for index, digit in enumerate(num):
            positions[int(digit)].append(index)

        # Fenwick tree counting the digits already moved to the output
        tree = [0] * (len(num) + 1)
        output: list[str] = []
        for _ in num:
            for queue in positions:
                if not queue:
                    continue
                index = queue[0]
                cost = index
                node = index
                while node:
                    cost -= tree[node]
                    node &= node - 1
                if cost > k:
                    continue
                k -= cost
                queue.popleft()
                output.append(num[index])
                node = index + 1
                while node < len(tree):
                    tree[node] += 1
                    node += node & -node
                break
        return "".join(output)
