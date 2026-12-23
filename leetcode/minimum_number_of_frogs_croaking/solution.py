class Solution:
    # Time: O(n)
    # Space: O(1)
    def min_number_of_frogs(self, croak_of_frogs: str) -> int:
        counts = [0] * 5
        active = 0
        frogs = 0
        for ch in croak_of_frogs:
            step = "croak".index(ch)
            counts[step] += 1
            if step == 0:
                active += 1
                frogs = max(frogs, active)
            elif counts[step] > counts[step - 1]:
                return -1
            elif step == 4:
                active -= 1
        return frogs if active == 0 else -1
