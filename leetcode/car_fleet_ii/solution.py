class Solution:
    # Time: O(n)
    # Space: O(n)
    def get_collision_times(self, cars: list[list[int]]) -> list[float]:
        answer = [-1.0] * len(cars)
        # Cars ahead that a rear car can still hit first, nearest on top
        stack: list[int] = []
        for i in range(len(cars) - 1, -1, -1):
            position, speed = cars[i]
            while stack:
                j = stack[-1]
                ahead_position, ahead_speed = cars[j]
                if speed > ahead_speed:
                    time = (ahead_position - position) / (speed - ahead_speed)
                    if answer[j] < 0 or time <= answer[j]:
                        answer[i] = time
                        break
                stack.pop()
            stack.append(i)
        return answer
