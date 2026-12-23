class Solution:
    # Time: O(n + K + C), K and C are the total lengths of keys and contained_boxes
    # Space: O(n)
    def max_candies(
        self,
        status: list[int],
        candies: list[int],
        keys: list[list[int]],
        contained_boxes: list[list[int]],
        initial_boxes: list[int],
    ) -> int:
        owned = [False] * len(status)
        openable = [bool(s) for s in status]
        stack: list[int] = []
        for box in initial_boxes:
            owned[box] = True
            if openable[box]:
                stack.append(box)

        total = 0
        while stack:
            box = stack.pop()
            total += candies[box]
            for key in keys[box]:
                if not openable[key]:
                    openable[key] = True
                    if owned[key]:
                        stack.append(key)
            for inner in contained_boxes[box]:
                owned[inner] = True
                if openable[inner]:
                    stack.append(inner)
        return total
