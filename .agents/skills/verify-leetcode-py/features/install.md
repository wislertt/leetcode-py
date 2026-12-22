# Install

## Sub-features

- `pip install`, `uv tool install` and `uvx` from the wheel.
- `pip install` from the sdist.
- The lowest Python that `requires-python` allows.

## How to get to it (user POV)

`pip install leetcode-py-sdk` or `uv tool install leetcode-py-sdk`, then `lcpy`.

## Driving it with a shell

`prepare` has already installed the wheel with `pip`.

```bash
set -euo pipefail
. "$(git rev-parse --git-dir)/verify-leetcode-py.sh"
cd "$RUN/practice"
export UV_TOOL_DIR="$RUN/tools" UV_TOOL_BIN_DIR="$RUN/tools-bin"
uv tool install --force "$WHEEL"
"$RUN/tools-bin/lcpy" --version
uvx --from "$WHEEL" lcpy --version
low=$(sed -n 's/^requires-python = ">=\(.*\)"/\1/p' "$RUN/src/pyproject.toml")
uv venv --clear --seed --python "$low" "$RUN/venv-low"
"$RUN/venv-low/bin/python" -m pip install --quiet "$SDIST"
"$RUN/venv-low/bin/python" -m pip check
"$RUN/venv-low/bin/python" --version
"$RUN/venv-low/bin/lcpy" --version
rm -rf "$RUN/low"
"$RUN/venv-low/bin/lcpy" gen -n 1 -o "$RUN/low"
test -f "$RUN/low/two_sum/solution.py"
```

Pass: exit 0, and every `lcpy --version` prints `99.0.0`.

## Gotchas

- The dependencies come from PyPI, so the first run needs the network.
