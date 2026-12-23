from bisect import bisect_left, insort
from typing import ClassVar


class TweetCounts:
    CHUNK_SIZES: ClassVar[dict[str, int]] = {"minute": 60, "hour": 3600, "day": 86400}

    # Time: O(1)
    # Space: O(n) for n recorded tweets over all calls
    def __init__(self) -> None:
        self.times: dict[str, list[int]] = {}

    # Time: O(n) to shift the sorted list of this name, O(log n) to search it
    # Space: O(1)
    def record_tweet(self, tweet_name: str, time: int) -> None:
        insort(self.times.setdefault(tweet_name, []), time)

    # Time: O(b + log n + k) for b chunks and k tweets inside the period
    # Space: O(b) for the output
    def get_tweet_counts_per_frequency(
        self, freq: str, tweet_name: str, start_time: int, end_time: int
    ) -> list[int]:
        size = self.CHUNK_SIZES[freq]
        counts = [0] * ((end_time - start_time) // size + 1)
        times = self.times.get(tweet_name, [])
        for i in range(bisect_left(times, start_time), len(times)):
            if times[i] > end_time:
                break
            counts[(times[i] - start_time) // size] += 1
        return counts
