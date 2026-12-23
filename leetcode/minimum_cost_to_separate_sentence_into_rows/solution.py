from collections import deque
from itertools import accumulate


class Solution:
    # Time: O(L) for a sentence of L characters: split, prefix sums, each word queued once
    # Space: O(L) for the words, the prefix sums, the costs and the queue
    def minimum_cost(self, sentence: str, k: int) -> int:
        # start[i] is where word i begins, so words i..j-1 take start[j] - start[i] - 1 characters
        start = list(accumulate((len(word) + 1 for word in sentence.split()), initial=0))
        words = len(start) - 1
        limit = k + 1
        cost = [0] * words

        def last_win(near: int, far: int) -> int:
            # Largest start[i] at which breaking before word `near` is no worse than before `far`
            gap = start[far] - start[near]
            rise = cost[far] - cost[near] + start[far] ** 2 - start[near] ** 2
            return max(rise // (2 * gap) - limit, start[far] - limit - 1)

        # Candidate next row starts, best first; a nearer one only gains as i moves left
        queue: deque[int] = deque()
        for i in range(words - 1, -1, -1):
            new = i + 1
            if new < words:
                while len(queue) > 1 and last_win(new, queue[-1]) >= last_win(queue[-1], queue[-2]):
                    queue.pop()
                queue.append(new)
            if start[words] - start[i] <= limit:
                continue
            while len(queue) > 1 and start[i] <= last_win(queue[1], queue[0]):
                queue.popleft()
            best = queue[0]
            cost[i] = cost[best] + (limit - start[best] + start[i]) ** 2
        return cost[0]
