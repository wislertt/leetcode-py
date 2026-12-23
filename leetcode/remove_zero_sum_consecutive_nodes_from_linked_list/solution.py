from leetcode_py import ListNode


class Solution:
    # Time: O(n)
    # Space: O(n)
    def remove_zero_sum_sublists(self, head: ListNode[int] | None) -> ListNode[int] | None:
        dummy = ListNode[int](0, head)
        last_with_prefix: dict[int, ListNode[int]] = {}

        prefix = 0
        node: ListNode[int] | None = dummy
        while node:
            prefix += node.val
            last_with_prefix[prefix] = node
            node = node.next

        prefix = 0
        node = dummy
        while node:
            prefix += node.val
            node.next = last_with_prefix[prefix].next
            node = node.next

        return dummy.next
