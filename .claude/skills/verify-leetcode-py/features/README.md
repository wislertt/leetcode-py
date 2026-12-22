# Feature map

One file per feature. `drive` means run the file's recipe, `tests` means `package-tests.md` covers it, and `not covered` gives the reason.

| Feature                               | Sub-feature                                                   | Coverage                                                                    |
| ------------------------------------- | ------------------------------------------------------------- | --------------------------------------------------------------------------- |
| [Package tests](package-tests.md)     | The repo's package and solution tests, against the wheel      | drive                                                                       |
| [Install](install.md)                 | `pip install`, `uv tool install`, `uvx`, the sdist            | drive                                                                       |
|                                       | The lowest supported Python                                   | drive                                                                       |
|                                       | Linux and Windows                                             | not covered: needs those hosts; CI runs the tests on Linux                  |
| [lcpy gen](lcpy-gen.md)               | By number, slug and tag, with `-d`, `-o` and `--force`        | drive                                                                       |
|                                       | Unknown number, slug and tag                                  | drive                                                                       |
|                                       | `--all`                                                       | not covered here: `test-reproducibility.yml` generates every problem in CI  |
| [lcpy list](lcpy-list.md)             | All problems, by tag, by difficulty                           | drive                                                                       |
| [lcpy scrape](lcpy-scrape.md)         | By slug and by number                                         | drive (by number is a known defect)                                         |
| [Practice a problem](practice.md)     | Red tests, a solution, green tests                            | drive                                                                       |
|                                       | The notebook, run from top to bottom                          | drive                                                                       |
| [Data structures](data-structures.md) | Conversion, equality and cycles                               | tests                                                                       |
|                                       | Text output, Graphviz diagrams, the fallback without Graphviz | drive                                                                       |
| [bake problem commands](bake.md)      | `p-gen`, `p-test`, `p-del`, `nb-to-py`, `check-test-cases`    | drive                                                                       |
|                                       | `gen-all-problems`, declined at its prompt                    | drive                                                                       |
|                                       | `check-consistency` without `--backup`                        | drive                                                                       |
|                                       | `gen-all-problems` accepted, `check-consistency --backup`     | not covered here: `test-reproducibility.yml` runs both in CI                |
|                                       | Repo upkeep (`lint`, `build`, `docs`, `brand`, deploys)       | not covered: maintainer commands; `prepare` runs `build` and CI runs `lint` |
