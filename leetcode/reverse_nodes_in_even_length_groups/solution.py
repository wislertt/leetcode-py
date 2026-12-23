from leetcode_py import ListNode


class Solution:
    # Time: O(n)
    # Space: O(1)
    def reverse_even_length_groups(self, head: ListNode[int] | None) -> ListNode[int] | None:
        prev = head
        size = 2
        while prev and prev.next:
            first = prev.next
            last = first
            count = 1
            while count < size and last.next:
                last = last.next
                count += 1

            if count % 2 == 0:
                after = last.next
                reversed_head = after
                node: ListNode[int] | None = first
                while node is not None and node is not after:
                    following = node.next
                    node.next = reversed_head
                    reversed_head = node
                    node = following
                prev.next = reversed_head
                prev = first
            else:
                prev = last
            size += 1
        return head
