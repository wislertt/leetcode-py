class Solution:
    # Time: O(m log m + n) for m boxes and n rooms
    # Space: O(m) for the sorted boxes
    def max_boxes_in_warehouse(self, boxes: list[int], warehouse: list[int]) -> int:
        # Tallest box first, each takes the outermost free room of a side that admits it.
        left, right = 0, len(warehouse) - 1
        for box in sorted(boxes, reverse=True):
            if left > right:
                break
            if box <= warehouse[left]:
                left += 1
            elif box <= warehouse[right]:
                right -= 1
        return left + len(warehouse) - 1 - right
