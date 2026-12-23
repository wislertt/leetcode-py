def run_tweet_counts(solution_class: type, operations: list[str], inputs: list[list[str | int]]):
    tweet_counts = None
    results: list[list[int] | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "TweetCounts":
            tweet_counts = solution_class()
            results.append(None)
        elif op == "recordTweet" and tweet_counts is not None:
            name, time = args
            assert isinstance(name, str) and isinstance(time, int)
            tweet_counts.record_tweet(name, time)
            results.append(None)
        elif op == "getTweetCountsPerFrequency" and tweet_counts is not None:
            freq, name, start, end = args
            assert isinstance(freq, str) and isinstance(name, str)
            assert isinstance(start, int) and isinstance(end, int)
            results.append(tweet_counts.get_tweet_counts_per_frequency(freq, name, start, end))
    return results, tweet_counts


def assert_tweet_counts(result: list[list[int] | None], expected: list[list[int] | None]) -> bool:
    assert result == expected
    return True
