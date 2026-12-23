class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def minimum_effort(self, tasks: list[list[int]]) -> int:
        # Run from the last task to the first: smallest minimum - actual goes last
        energy = 0
        for actual, minimum in sorted(tasks, key=lambda task: task[1] - task[0]):
            energy = max(energy + actual, minimum)
        return energy
