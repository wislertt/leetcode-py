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
from helpers import assert_watched_videos_by_friends, run_watched_videos_by_friends
from solution import Solution

# %%
# Example test case
watched_videos = [["A", "B"], ["C"], ["B", "C"], ["D"]]
friends = [[1, 2], [0, 3], [0, 3], [1, 2]]
id = 0
level = 1
expected = ["B", "C"]

# %%
result = run_watched_videos_by_friends(Solution, watched_videos, friends, id, level)
result

# %%
assert_watched_videos_by_friends(result, expected)
