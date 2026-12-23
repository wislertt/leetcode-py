from __future__ import annotations


class PolyNode:
    def __init__(self, x: int = 0, y: int = 0, next: PolyNode | None = None):
        self.coefficient = x
        self.power = y
        self.next = next


class Solution:
    # Time: O(m + n) for the term counts m and n of the two polynomials
    # Space: O(1) extra, the input nodes are relinked into the sum
    def add_poly(self, poly1: PolyNode | None, poly2: PolyNode | None) -> PolyNode | None:
        dummy = tail = PolyNode()
        while poly1 is not None and poly2 is not None:
            if poly1.power > poly2.power:
                tail.next = tail = poly1
                poly1 = poly1.next
            elif poly1.power < poly2.power:
                tail.next = tail = poly2
                poly2 = poly2.next
            else:
                poly1.coefficient += poly2.coefficient
                if poly1.coefficient != 0:
                    tail.next = tail = poly1
                poly1, poly2 = poly1.next, poly2.next
        tail.next = poly1 if poly1 is not None else poly2
        return dummy.next
