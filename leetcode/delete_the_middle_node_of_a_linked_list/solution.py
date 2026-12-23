from leetcode_py import ListNode


class Solution:
    # Time: O(n)
    # Space: O(1)
    def delete_middle(self, head: ListNode[int] | None) -> ListNode[int] | None:
        if head is None or head.next is None:
            return None
        slow: ListNode[int] = head
        fast = head.next.next
        while fast is not None and fast.next is not None:
            assert slow.next is not None
            slow = slow.next
            fast = fast.next.next
        assert slow.next is not None
        slow.next = slow.next.next
        return head
