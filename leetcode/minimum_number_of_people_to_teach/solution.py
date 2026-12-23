from collections import Counter


class Solution:
    # m users, f friendships, s = total size of languages, k = most languages one user knows
    # Time: O(s + f * k)
    # Space: O(s + m)
    def minimum_teachings(
        self, n: int, languages: list[list[int]], friendships: list[list[int]]
    ) -> int:
        del n  # only languages that a stuck user already speaks can be optimal
        known = [set(spoken) for spoken in languages]
        stuck = {
            user for u, v in friendships if known[u - 1].isdisjoint(known[v - 1]) for user in (u, v)
        }
        speakers = Counter(language for user in stuck for language in known[user - 1])
        return len(stuck) - max(speakers.values(), default=0)
