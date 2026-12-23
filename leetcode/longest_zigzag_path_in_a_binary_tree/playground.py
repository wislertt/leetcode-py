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
from helpers import assert_longest_zig_zag, run_longest_zig_zag
from solution import Solution

# %%
# Example test case
root_list = [1, 1, 1, None, 1, None, None, 1, 1, None, 1]
expected = 4

# %%
result = run_longest_zig_zag(Solution, root_list)
result

# %%
assert_longest_zig_zag(result, expected)
