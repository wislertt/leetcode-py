class Solution:
    # Time: O(n * m + m^n), m <= 28 moves per piece, each a constant 8 x 8 x 8 bit mask
    # Space: O(n * m)
    def count_combinations(self, pieces: list[str], positions: list[list[int]]) -> int:
        straight = ((1, 0), (-1, 0), (0, 1), (0, -1))
        diagonal = ((1, 1), (1, -1), (-1, 1), (-1, -1))
        directions = {"rook": straight, "bishop": diagonal, "queen": straight + diagonal}

        def path_mask(r: int, c: int, dr: int, dc: int, distance: int) -> int:
            # Bit t * 64 + square is set when the piece is on that square at second t
            mask = 0
            for t in range(8):
                k = min(t, distance)
                mask |= 1 << (t * 64 + (r + dr * k) * 8 + c + dc * k)
            return mask

        moves: list[list[int]] = []
        for piece, (row, col) in zip(pieces, positions, strict=True):
            r, c = row - 1, col - 1
            options = [path_mask(r, c, 0, 0, 0)]
            for dr, dc in directions[piece]:
                distance = 1
                while 0 <= r + dr * distance < 8 and 0 <= c + dc * distance < 8:
                    options.append(path_mask(r, c, dr, dc, distance))
                    distance += 1
            moves.append(options)

        def backtrack(i: int, occupied: int) -> int:
            if i == len(moves):
                return 1
            return sum(backtrack(i + 1, occupied | m) for m in moves[i] if not occupied & m)

        return backtrack(0, 0)
