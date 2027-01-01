from pathlib import Path
from types import ModuleType

import gen_catalog
import gen_problems
import pytest


@pytest.mark.parametrize(
    "script, render, pages_dir",
    [
        (gen_catalog, "render_all", "CATALOG_DIR"),
        (gen_problems, "render_pages", "PROBLEMS_DOCS_DIR"),
    ],
)
def test_generated_docs_have_lf_endings_on_windows(
    script: ModuleType,
    render: str,
    pages_dir: str,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    write_text = Path.write_text

    def write_text_on_windows(
        path: Path,
        data: str,
        encoding: str | None = None,
        errors: str | None = None,
        newline: str | None = None,
    ) -> int:
        return write_text(path, data, encoding, errors, "\r\n" if newline is None else newline)

    page = tmp_path / "page.mdx"
    monkeypatch.setattr(Path, "write_text", write_text_on_windows)
    monkeypatch.setattr(script, render, lambda *_: {page: "first\nsecond\n"})
    monkeypatch.setattr(script, pages_dir, tmp_path)
    monkeypatch.setattr("sys.argv", [script.__name__])

    script.main()

    assert page.read_bytes() == b"first\nsecond\n"
