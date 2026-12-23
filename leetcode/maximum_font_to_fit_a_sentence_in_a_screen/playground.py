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
from helpers import assert_max_font, run_max_font
from solution import Solution

# %%
# Example test case
text = "helloworld"
w = 80
h = 20
fonts = [6, 8, 10, 12, 14, 16, 18, 24, 36]
extra_widths = {"w": 1}
extra_height = 0
expected = 6

# %%
result = run_max_font(Solution, text, w, h, fonts, extra_widths, extra_height)
result

# %%
assert_max_font(result, expected)
