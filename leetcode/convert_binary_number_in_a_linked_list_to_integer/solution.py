from leetcode_py import ListNode


class Solution:
    # Time: O(n)
    # Space: O(1)
    def get_decimal_value(self, head: ListNode[int] | None) -> int:
        value = 0
        while head is not None:
            value = value * 2 + head.val
            head = head.next
        return value
