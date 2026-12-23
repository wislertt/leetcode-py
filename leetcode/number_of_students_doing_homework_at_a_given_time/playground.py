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
from helpers import assert_busy_student, run_busy_student
from solution import Solution

# %%
# Example test case
start_time = [1, 2, 3]
end_time = [3, 2, 7]
query_time = 4
expected = 1

# %%
result = run_busy_student(Solution, start_time, end_time, query_time)
result

# %%
assert_busy_student(result, expected)
