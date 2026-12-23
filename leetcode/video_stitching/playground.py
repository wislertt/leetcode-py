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
from helpers import assert_video_stitching, run_video_stitching
from solution import Solution

# %%
# Example test case
clips = [[0, 2], [4, 6], [8, 10], [1, 9], [1, 5], [5, 9]]
time = 10
expected = 3

# %%
result = run_video_stitching(Solution, clips, time)
result

# %%
assert_video_stitching(result, expected)
