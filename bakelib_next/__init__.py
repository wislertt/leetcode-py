"""Staging area for bakelib changes, used by bakefile.py until they ship upstream.

Each class subclasses the bakelib class of the same name. To upstream one, move
its method bodies into the module named in its docstring, then import it from
bakelib again and delete it here.

TODO: move to bakefile (wislertt/bakefile), then delete this package.
- mintlify.py: MintlifySpace runs docs_check in _lint_slow, not _lint_fast
  (bakefile .tracker/backlog/mintlify-docs-check-slow-lint.md).
After the release, import MintlifySpace from bakelib in bakefile.py.

Cleanup when deleting this package:
- bakefile.py: drop the `from bakelib_next import ...` line.
- pyproject.toml: drop "bakelib_next" from [tool.deptry] extend_exclude.
"""

from bakelib_next.mintlify import MintlifySpace

__all__ = ["MintlifySpace"]
