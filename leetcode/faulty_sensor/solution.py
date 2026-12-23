class Solution:
    # Time: O(n)
    # Space: O(1)
    def bad_sensor(self, sensor1: list[int], sensor2: list[int]) -> int:
        last = len(sensor1) - 1
        i = 0
        while i < last and sensor1[i] == sensor2[i]:
            i += 1
        for j in range(i, last):
            if sensor1[j + 1] != sensor2[j]:
                return 1
            if sensor1[j] != sensor2[j + 1]:
                return 2
        return -1
