# Practice a problem

## Sub-features

- The tests fail on the generated stub and pass with a solution.
- The generated notebook runs from top to bottom and draws its result.

## How to get to it (user POV)

`lcpy gen`, then `python -m pytest test_solution.py` and `playground.ipynb` in the problem folder.

## Driving it with pytest and Jupyter

The solutions come from the repo's solved problems, so this also checks them against the templates in the wheel.

```bash
set -euo pipefail
. "$(git rev-parse --git-dir)/verify-leetcode-py.sh"
rm -rf "$RUN/practice/solve"
mkdir "$RUN/practice/solve"
cd "$RUN/practice/solve"
lcpy gen -s two_sum -s invert_binary_tree -s linked_list_cycle -s clone_graph
for p in two_sum invert_binary_tree linked_list_cycle clone_graph; do
    if (cd $p && python -m pytest -q test_solution.py); then echo "$p: the stub passes" >&2; exit 1; fi
    cp "$RUN/src/leetcode/$p/solution.py" $p/
    (cd $p && python -m pytest -q test_solution.py)
    jupyter nbconvert --to html --execute $p/playground.ipynb
done
grep -c '<svg' invert_binary_tree/playground.html
grep -c '<svg' clone_graph/playground.html
```

Pass: exit 0, each problem goes from failed tests to only passed tests, and both counts are above 0.

## Gotchas

- `pytest` and `jupyter` are not dependencies of the package, so `prepare` installs them.
- `nbconvert` stops with the traceback when a cell fails, such as the last cell's check on a stub.
