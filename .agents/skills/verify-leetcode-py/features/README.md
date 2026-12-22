# Feature map

One file per feature. `drive` means run the file's recipe, `tests` means `package-tests.md` covers it, and `not covered` gives the reason.

| Feature                               | Sub-feature                                                   | Coverage                                                                      |
| ------------------------------------- | ------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| [Package tests](package-tests.md)     | The repo's package and solution tests, against the wheel      | drive                                                                         |
| [Install](install.md)                 | `pip install`, `uv tool install`, `uvx`, the sdist            | drive                                                                         |
|                                       | The lowest supported Python                                   | drive                                                                         |
|                                       | Linux and Windows                                             | not covered: needs those hosts; CI runs the unit and end-to-end tests on both |
| [lcpy gen](lcpy-gen.md)               | By number, slug and tag, with `-d`, `-o` and `--force`        | drive                                                                         |
|                                       | Unknown number, slug, tag and difficulty                      | drive                                                                         |
|                                       | `--all`                                                       | not covered here: `test-reproducibility.yml` generates every problem in CI    |
| [lcpy list](lcpy-list.md)             | All problems, by tag, by difficulty                           | drive                                                                         |
| [lcpy scrape](lcpy-scrape.md)         | By slug and by number                                         | drive                                                                         |
| [Practice a problem](practice.md)     | Red tests, a solution, green tests                            | drive                                                                         |
|                                       | The notebook, run from top to bottom                          | drive                                                                         |
| [Data structures](data-structures.md) | Conversion, equality and cycles                               | tests                                                                         |
|                                       | Text output, Graphviz diagrams, the fallback without Graphviz | drive                                                                         |
| [bake problem commands](bake.md)      | `p-gen`, `p-test`, `p-del`, `nb-to-py`, `check-test-cases`    | drive                                                                         |
|                                       | `gen-all-problems`, declined at its prompt                    | drive                                                                         |
|                                       | `check-consistency` without `--backup`                        | drive                                                                         |
|                                       | `gen-all-problems` accepted, `check-consistency --backup`     | not covered here: `test-reproducibility.yml` runs both in CI                  |
|                                       | Repo upkeep (`lint`, `build`, `docs`, `brand`, deploys)       | not covered: maintainer commands; `prepare` runs `build` and CI runs `lint`   |

## Source paths

The features to drive for a changed path. A path under several rows drives all of them, and a path in no row drives none.

| Changed path                                                                                                                                                                     | Features                                                       |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------- |
| `pyproject.toml`, `uv.lock`                                                                                                                                                      | every feature                                                  |
| `src/leetcode_py/__init__.py`, `src/leetcode_py/cli/main.py`, `src/leetcode_py/cli/__init__.py`, `src/leetcode_py/cli/commands/__init__.py`, `src/leetcode_py/tools/__init__.py` | every feature                                                  |
| `src/`                                                                                                                                                                           | Package tests                                                  |
| `src/leetcode_py/cli/commands/gen.py`, `src/leetcode_py/tools/generator.py`                                                                                                      | lcpy gen, Install, Practice a problem, bake problem commands   |
| `src/leetcode_py/cli/commands/list.py`                                                                                                                                           | lcpy list                                                      |
| `src/leetcode_py/cli/commands/scrape.py`, `src/leetcode_py/tools/scraper.py`, `src/leetcode_py/tools/parser.py`                                                                  | lcpy scrape                                                    |
| `src/leetcode_py/cli/utils/`                                                                                                                                                     | lcpy gen, lcpy list, lcpy scrape, bake problem commands        |
| `src/leetcode_py/cli/resources/`                                                                                                                                                 | lcpy gen, lcpy list, Practice a problem, bake problem commands |
| `src/leetcode_py/data_structures/`                                                                                                                                               | Data structures, Practice a problem                            |
| `src/leetcode_py/tools/logged_test.py`                                                                                                                                           | Practice a problem                                             |
| `src/leetcode_py/tools/check_test_cases.py`, `bakefile.py`                                                                                                                       | bake problem commands                                          |
| `.mise.toml`                                                                                                                                                                     | Data structures, Practice a problem                            |
| `leetcode/`                                                                                                                                                                      | Package tests, Practice a problem, bake problem commands       |
| `tests/` apart from `tests/repo/` and `tests/e2e/`                                                                                                                               | Package tests                                                  |
