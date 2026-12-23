from leetcode_py import ListNode


class Solution:
    # Time: O(n)
    # Space: O(n)
    def next_larger_nodes(self, head: ListNode[int] | None) -> list[int]:
        answer: list[int] = []
        pending: list[tuple[int, int]] = []
        node = head

        while node:
            while pending and pending[-1][1] < node.val:
                index, _ = pending.pop()
                answer[index] = node.val
            pending.append((len(answer), node.val))
            answer.append(0)
            node = node.next

        return answer
