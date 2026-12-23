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
from helpers import assert_decode_ciphertext, run_decode_ciphertext
from solution import Solution

# %%
# Example test case
encoded_text = "ch   ie   pr"
rows = 3
expected = "cipher"

# %%
result = run_decode_ciphertext(Solution, encoded_text, rows)
result

# %%
assert_decode_ciphertext(result, expected)
