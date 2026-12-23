[![tests](https://img.shields.io/github/actions/workflow/status/wislertt/leetcode-py/cd.yml?branch=main&label=tests&logo=github)](https://github.com/wislertt/leetcode-py/actions/workflows/cd.yml)
[![release](https://img.shields.io/github/actions/workflow/status/wislertt/leetcode-py/cd.yml?branch=main&label=release&logo=github)](https://github.com/wislertt/leetcode-py/actions/workflows/cd.yml)
[![Quality Gate Status](https://sonarcloud.io/api/project_badges/measure?project=wislertt_leetcode-py&metric=alert_status)](https://sonarcloud.io/summary/new_code?id=wislertt_leetcode-py)
[![Security Rating](https://sonarcloud.io/api/project_badges/measure?project=wislertt_leetcode-py&metric=security_rating)](https://sonarcloud.io/summary/new_code?id=wislertt_leetcode-py)
[![Vulnerabilities](https://sonarcloud.io/api/project_badges/measure?project=wislertt_leetcode-py&metric=vulnerabilities)](https://sonarcloud.io/summary/new_code?id=wislertt_leetcode-py)
[![codecov](https://codecov.io/gh/wislertt/leetcode-py/graph/badge.svg?token=TI97VUIA4Z)](https://codecov.io/gh/wislertt/leetcode-py)
[![pypi](https://img.shields.io/pypi/v/leetcode-py-sdk.svg?color=blue)](https://pypi.python.org/pypi/leetcode-py-sdk)
[![downloads](https://static.pepy.tech/personalized-badge/leetcode-py-sdk?period=total&units=international_system&left_color=grey&right_color=blue&left_text=pypi%20downloads)](https://pepy.tech/projects/leetcode-py-sdk)
[![python](https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13%20%7C%203.14%20%7C%203.15-blue?logo=python)](https://github.com/wislertt/leetcode-py/)
[![Star ⭐](https://img.shields.io/github/stars/wislertt/leetcode-py?style=flat&logo=github&color=ffcc00)](https://github.com/wislertt/leetcode-py)
[![Sponsor 💖](https://img.shields.io/badge/Sponsor-💖-pink?style=flat)](https://github.com/sponsors/wislertt)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://cdn.jsdelivr.net/gh/wislertt/leetcode-py@main/docs/site/img/brand/leetcode-py-lockup-dark.svg">
    <img src="https://cdn.jsdelivr.net/gh/wislertt/leetcode-py@main/docs/site/img/brand/leetcode-py-lockup.svg" width="360" alt="leetcode-py logo">
  </picture>
</p>

# leetcode-py

A Python package to generate professional LeetCode practice environments: a problem README, a typed solution stub, a parametrized pytest suite with 11+ cases, helpers, and a playground notebook, all from JSON templates. Full documentation lives at [leetcode-py.wisl.dev](https://leetcode-py.wisl.dev).

## 🚀 Quick Start

Requires **Python 3.11+**. [Graphviz](https://graphviz.org/download/) is optional: it draws diagrams in Jupyter.

```bash
mkdir my-practice && cd my-practice   # lcpy writes into the current directory

python3 -m venv .venv
source .venv/bin/activate
pip install leetcode-py-sdk pytest   # pytest runs the tests

lcpy gen -n 1                      # Two Sum, into ./two_sum
lcpy gen -t grind-75 -o grind-75   # all of Grind 75, into ./grind-75
lcpy list -t blind-75              # list the Blind 75 problems

cd two_sum
python -m pytest test_solution.py  # fails until you solve it
# Edit solution.py, then rerun the tests
```

On Windows, use `py -m venv .venv`, then `.venv\Scripts\activate`. For `uv`, see [Installation](https://leetcode-py.wisl.dev/getting-started/installation). The [Quickstart](https://leetcode-py.wisl.dev/getting-started/quickstart) walks through a solution, and the [CLI guide](https://leetcode-py.wisl.dev/cli/lcpy) lists every option.

<p align="center">
  <img src="https://cdn.jsdelivr.net/gh/wislertt/leetcode-py@main/docs/site/img/preview/lcpy-preview.gif" width="720" alt="lcpy gen, pytest red to green, and an ASCII tree in the terminal">
</p>

**What makes this different:**

- 🎨 **[Visual Debugging](https://leetcode-py.wisl.dev/practice/visualizations)**: TreeNode, ListNode, and GraphNode render as Graphviz diagrams in Jupyter and clean ASCII in the terminal
- 🧪 **[Production Testing](https://leetcode-py.wisl.dev/practice/testing)**: Comprehensive test suites with edge cases and reproducibility verification
- 🚀 **Modern Python**: PEP 585/604 type hints, uv, and professional tooling
- ⚡ **[Powerful CLI](https://leetcode-py.wisl.dev/cli/lcpy)**: Generate problems anywhere with `lcpy` command

## 🗂️ Collections

<!-- problem-count:start -->2170<!-- problem-count:end --> problems, ready to generate, across seven complete collections. Browse them all in the [catalog](https://leetcode-py.wisl.dev/catalog):

| Collection                                                           | What it is                                                  |
| -------------------------------------------------------------------- | ----------------------------------------------------------- |
| [Grind 75](https://leetcode-py.wisl.dev/catalog/grind-75)            | Essential coding interview questions, time-boxed study plan |
| [Grind](https://leetcode-py.wisl.dev/catalog/grind)                  | 169 problems; Grind 75 plus the extended edition            |
| [Blind 75](https://leetcode-py.wisl.dev/catalog/blind-75)            | The original curated list                                   |
| [NeetCode 150](https://leetcode-py.wisl.dev/catalog/neetcode-150)    | Comprehensive coverage by topic                             |
| [NeetCode 250](https://leetcode-py.wisl.dev/catalog/neetcode-250)    | NeetCode 150 plus 100 more                                  |
| [NeetCode All](https://leetcode-py.wisl.dev/catalog/neetcode)        | The complete neetcode.io list; coverage still growing       |
| [AlgoMaster 75](https://leetcode-py.wisl.dev/catalog/algo-master-75) | Curated algorithmic mastery problems                        |

## 🛠️ Development

For contributors. To practise, the [Quick Start](#-quick-start) is all you need.

To add a problem with your coding agent, follow [Add one problem with your agent](https://github.com/wislertt/leetcode-py/blob/main/CONTRIBUTING.md#add-one-problem-with-your-agent): it goes from a fork to a pull request. Problems in `leetcode/` are generated from JSON templates. For repo tasks see the [bakefile guide](https://leetcode-py.wisl.dev/contributing/bakefile).

- 🤖 **[LLM-Assisted Workflow](https://leetcode-py.wisl.dev/contributing/problem-creation)**: Generate new problems instantly with AI assistance
- 📊 **Quality Assurance**: 95%+ test coverage, security scanning, automated linting

## 📖 Documentation

- [Why leetcode-py](https://leetcode-py.wisl.dev/getting-started/why-leetcode-py)
- [Installation](https://leetcode-py.wisl.dev/getting-started/installation)
- [Problem anatomy](https://leetcode-py.wisl.dev/practice/problem-anatomy)
- [Testing pattern](https://leetcode-py.wisl.dev/practice/testing)
- [Visualizations](https://leetcode-py.wisl.dev/practice/visualizations)
- [Notebook workflow](https://leetcode-py.wisl.dev/practice/notebooks)
- [CLI reference](https://leetcode-py.wisl.dev/cli/lcpy)
- [Contributing](https://github.com/wislertt/leetcode-py/blob/main/CONTRIBUTING.md)

## 💖 Support This Project

If you find this project helpful, please consider **starring the repo ⭐** or **sponsoring my work 💖**.

[![Star ⭐](https://img.shields.io/github/stars/wislertt/leetcode-py?style=flat&logo=github&color=ffcc00)](https://github.com/wislertt/leetcode-py)
[![Sponsor 💖](https://img.shields.io/badge/Sponsor-💖-pink?style=flat)](https://github.com/sponsors/wislertt)

## License

Apache-2.0. See [LICENSE](LICENSE).
