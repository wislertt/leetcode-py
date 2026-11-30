"""Target: bakelib/spaces/misc/mintlify.py."""

import bakelib


class MintlifySpace(bakelib.MintlifySpace):
    def _lint_fast(self) -> None:
        # skip upstream MintlifySpace._lint_fast (docs_check), but keep the rest of the MRO
        super(bakelib.MintlifySpace, self)._lint_fast()

    def _lint_slow(self) -> None:
        super()._lint_slow()
        self.docs_check()
