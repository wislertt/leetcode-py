class Solution:
    # Time: O(b + h * w * 2^w) for b bricks, h = height and w = width
    # Space: O(b + 2^w)
    def build_wall(self, height: int, width: int, bricks: list[int]) -> int:
        mod = 1_000_000_007
        sizes = set(bricks)
        # Bit i of a row mask marks a joint at position i + 1
        joints = width - 1
        size = 1 << joints
        rows: list[int] = []
        for mask in range(size):
            start = 0
            for end in range(1, width + 1):
                if end == width or mask >> (end - 1) & 1:
                    if end - start not in sizes:
                        break
                    start = end
            if start == width:
                rows.append(mask)

        ways = [0] * size
        for row in rows:
            ways[row] = 1
        for _ in range(height - 1):
            # Sum over subsets: ways[mask] becomes the total of all rows inside mask
            for bit in range(joints):
                for mask in range(size):
                    if mask >> bit & 1:
                        ways[mask] += ways[mask ^ (1 << bit)]
            above = [0] * size
            for row in rows:
                above[row] = ways[(size - 1) ^ row] % mod
            ways = above
        return sum(ways) % mod
