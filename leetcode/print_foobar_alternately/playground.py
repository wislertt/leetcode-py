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
from helpers import assert_foo_bar, run_foo_bar
from solution import FooBar

# %%
# Example test case
n = 2
bar_first = False
expected = "foobarfoobar"

# %%
result = run_foo_bar(FooBar, n, bar_first)
result

# %%
assert_foo_bar(result, expected)
