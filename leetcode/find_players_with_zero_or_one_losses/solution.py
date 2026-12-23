class Solution:
    # Time: O(n + p log p) for n matches and p distinct players
    # Space: O(p)
    def find_winners(self, matches: list[list[int]]) -> list[list[int]]:
        losses: dict[int, int] = {}
        for winner, loser in matches:
            losses.setdefault(winner, 0)
            losses[loser] = losses.get(loser, 0) + 1

        unbeaten: list[int] = []
        one_loss: list[int] = []
        for player in sorted(losses):
            if losses[player] == 0:
                unbeaten.append(player)
            elif losses[player] == 1:
                one_loss.append(player)
        return [unbeaten, one_loss]
