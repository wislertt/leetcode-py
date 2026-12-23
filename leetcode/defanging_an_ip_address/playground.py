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
from helpers import assert_defang_ip_addr, run_defang_ip_addr
from solution import Solution

# %%
# Example test case
address = "1.1.1.1"
expected = "1[.]1[.]1[.]1"

# %%
result = run_defang_ip_addr(Solution, address)
result

# %%
assert_defang_ip_addr(result, expected)
