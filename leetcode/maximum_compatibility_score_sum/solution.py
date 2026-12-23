class Solution:
    # Time: O(m^2 * n + m * 2^m)
    # Space: O(m^2 + 2^m)
    def max_compatibility_sum(self, students: list[list[int]], mentors: list[list[int]]) -> int:
        m = len(students)
        scores = [
            [sum(a == b for a, b in zip(student, mentor, strict=True)) for mentor in mentors]
            for student in students
        ]

        # best[mask]: top score when the first popcount(mask) students take the mentors in mask
        best = [0] * (1 << m)
        for mask in range(1, 1 << m):
            student = mask.bit_count() - 1
            best[mask] = max(
                best[mask ^ (1 << j)] + scores[student][j] for j in range(m) if mask >> j & 1
            )
        return best[-1]
