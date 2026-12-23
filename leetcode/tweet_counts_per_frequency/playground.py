# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.19.8
#   kernelspec:
#     display_name: leetcode-py-py3.13
#     language: python
#     name: python3
# ---

# %%
from helpers import assert_tweet_counts, run_tweet_counts
from solution import TweetCounts

# %%
# Example test case
operations = [
    "TweetCounts",
    "recordTweet",
    "recordTweet",
    "recordTweet",
    "getTweetCountsPerFrequency",
    "getTweetCountsPerFrequency",
    "recordTweet",
    "getTweetCountsPerFrequency",
]
inputs = [
    [],
    ["tweet3", 0],
    ["tweet3", 60],
    ["tweet3", 10],
    ["minute", "tweet3", 0, 59],
    ["minute", "tweet3", 0, 60],
    ["tweet3", 120],
    ["hour", "tweet3", 0, 210],
]
expected = [None, None, None, None, [2], [2, 1], None, [4]]

# %%
result, tweet_counts = run_tweet_counts(TweetCounts, operations, inputs)
print(result)
tweet_counts

# %%
assert_tweet_counts(result, expected)
