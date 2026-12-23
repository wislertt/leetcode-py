class Solution:
    # Time: O(n^2), n slices: two passes, each over n / 3 picks per slice
    # Space: O(n)
    def max_size_slices(self, slices: list[int]) -> int:
        # The process can realise exactly the sets of n / 3 non-adjacent slices on the circle
        picks = len(slices) // 3

        def best_line(values: list[int]) -> int:
            previous = [0] * (picks + 1)
            current = [0] * (picks + 1)
            for value in values:
                taken = [0] + [total + value for total in previous[:-1]]
                previous, current = current, list(map(max, current, taken))
            return current[picks]

        # The first and last slices are neighbours, so one of them is always left out
        return max(best_line(slices[:-1]), best_line(slices[1:]))
