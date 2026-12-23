class Solution:
    # Time: O(n * d), n balls, d digits of high_limit
    # Space: O(d), at most 9 * d + 1 boxes
    def count_balls(self, low_limit: int, high_limit: int) -> int:
        boxes: dict[int, int] = {}
        for ball in range(low_limit, high_limit + 1):
            box = 0
            while ball:
                ball, digit = divmod(ball, 10)
                box += digit
            boxes[box] = boxes.get(box, 0) + 1
        return max(boxes.values())
