from leetcode_py import ListNode


class Solution:
    # Time: O(n)
    # Space: O(1)
    def sort_linked_list(self, head: ListNode[int] | None) -> ListNode[int] | None:
        if head is None:
            return None
        prev = head
        curr = head.next
        while curr is not None:
            following = curr.next
            if curr.val < 0:
                # Negatives appear in descending order, so moving each to the front sorts them
                prev.next = following
                curr.next = head
                head = curr
            else:
                prev = curr
            curr = following
        return head
