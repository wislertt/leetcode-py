class Solution:
    # Time: O(n + k) for n logs
    # Space: O(n + k)
    def finding_users_active_minutes(self, logs: list[list[int]], k: int) -> list[int]:
        minutes: dict[int, set[int]] = {}
        for user, minute in logs:
            minutes.setdefault(user, set()).add(minute)

        answer = [0] * k
        for active in minutes.values():
            answer[len(active) - 1] += 1
        return answer
