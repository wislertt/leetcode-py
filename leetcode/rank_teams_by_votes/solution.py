class Solution:
    # Time: O(n * m + m^2 * log(m)) for n votes of m teams, sorting compares m-long keys
    # Space: O(m^2)
    def rank_teams(self, votes: list[str]) -> str:
        counts = {team: [0] * len(votes[0]) for team in votes[0]}
        for vote in votes:
            for position, team in enumerate(vote):
                counts[team][position] -= 1
        return "".join(sorted(counts, key=lambda team: (counts[team], team)))
