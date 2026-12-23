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
from helpers import assert_fizz_buzz_multithreaded, run_fizz_buzz_multithreaded
from solution import FizzBuzz

# %%
# Example test case
n = 5
start_order = ["fizz", "buzz", "fizzbuzz", "number"]
expected: list[int | str] = [1, 2, "fizz", 4, "buzz"]

# %%
result = run_fizz_buzz_multithreaded(FizzBuzz, n, start_order)
result

# %%
assert_fizz_buzz_multithreaded(result, expected)
