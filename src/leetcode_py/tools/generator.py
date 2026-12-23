import json
import re
import shutil
import subprocess
import tempfile
from importlib.metadata import version
from pathlib import Path

import typer
from cookiecutter.main import cookiecutter
from ruff.__main__ import find_ruff_bin
from ty.__main__ import find_ty_bin

from leetcode_py.cli.utils.problem_finder import get_tags_for_problem

_PROBLEM_NAME_RE = re.compile(r"[a-z][a-z0-9_]*")
# Windows refuses a command line over 32,767 characters; the rest is room for the tool and flags.
_MAX_PATHS_LENGTH = 24_000


def load_json_data(json_path: Path) -> dict:
    if not json_path.exists():
        typer.echo(f"Error: {json_path} not found", err=True)
        raise typer.Exit(1)

    try:
        with open(json_path, encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError) as e:
        typer.echo(f"Error reading {json_path}: {e}", err=True)
        raise typer.Exit(1) from None


def validate_problem_name(problem_name: str) -> None:
    if not _PROBLEM_NAME_RE.fullmatch(problem_name):
        typer.echo(f"Error: Invalid problem name '{problem_name}'", err=True)
        raise typer.Exit(1)


def check_problem_exists(problem_name: str, output_dir: Path, force: bool) -> None:
    if not force:
        base_dir = output_dir.resolve()
        problem_dir = (base_dir / problem_name).resolve()
        if not problem_dir.is_relative_to(base_dir):
            typer.echo(f"Error: Invalid problem name '{problem_name}'", err=True)
            raise typer.Exit(1)
        if problem_dir.exists():
            typer.echo(
                f"Error: Problem '{problem_name}' already exists. "
                "Use --force to overwrite it, including your own solution.py.",
                err=True,
            )
            raise typer.Exit(1)


def _missing_import_rule() -> str:
    # ty 0.0.98 warns about the old name, and ty before 0.0.97 does not know the new one.
    ty_version = tuple(int(part) for part in re.findall(r"\d+", version("ty"))[:3])
    return "import-not-found" if ty_version >= (0, 0, 98) else "unresolved-import"


def _split_by_length(paths: list[str]) -> list[list[str]]:
    batches: list[list[str]] = []
    length = 0
    for path in paths:
        added = len(path) + len('"" ')
        if not batches or length + added > _MAX_PATHS_LENGTH:
            batches.append([])
            length = 0
        batches[-1].append(path)
        length += added
    return batches


def batch_format_and_check(directories: list[Path], run_ty: bool = True) -> None:
    if not directories:
        return

    # Filter to only existing directories
    existing_dirs = [d for d in directories if d.exists()]
    if not existing_dirs:
        return

    for dir_paths in _split_by_length([str(d) for d in existing_dirs]):
        _format_and_check(dir_paths, run_ty)


def _format_and_check(dir_paths: list[str], run_ty: bool) -> None:
    ruff_bin = find_ruff_bin()
    ty_bin = find_ty_bin()

    # pyproject.toml's rules without PLW1514, which ruff ignores unless preview is on
    ruff_rules = "ARG,B,C4,E,F,I,N,PGH,PIE,PYI,RUF,SIM,UP"

    max_retries = 2

    for _ in range(max_retries):
        # 1. ruff format (all of the batch's directories in one call)
        result_format = subprocess.run(
            [ruff_bin, "format", "--exit-non-zero-on-format", *dir_paths],
            check=False,
        )

        # 2. ruff check --fix (ignore ARG002 in solution.py, B018 in playground files)
        result_check = subprocess.run(
            [
                ruff_bin,
                "check",
                "--select",
                ruff_rules,
                "--per-file-ignores",
                "**/solution.py:ARG002",
                "--per-file-ignores",
                "**/playground.ipynb:B018",
                "--per-file-ignores",
                "**/playground.py:B018",
                "--fix",
                "--exit-non-zero-on-fix",
                "--line-length",
                "100",
                *dir_paths,
            ],
            check=False,
        )

        # 3. ty check (ignore missing imports)
        result_ty = (
            subprocess.run(
                [
                    ty_bin,
                    "check",
                    "--error-on-warning",
                    "--no-progress",
                    "--ignore",
                    _missing_import_rule(),
                    *dir_paths,
                ],
                check=False,
            )
            if run_ty
            # Sentinel success: caller runs ty itself afterward (bake lint).
            else subprocess.CompletedProcess([], 0)
        )

        # If all passed, break early
        if (
            result_format.returncode == 0
            and result_check.returncode == 0
            and result_ty.returncode == 0
        ):
            break


def merge_tags(data: dict) -> dict:
    """Merge tags from get_tags_for_problem with existing JSON tags."""
    problem_name = data.get("problem_name", "")
    if not problem_name:
        return data

    # Get tags from tag system
    system_tags = get_tags_for_problem(problem_name)

    # Get existing tags from JSON
    existing_tags = data.get("_tags", {}).get("list", [])

    # Merge and deduplicate tags
    all_tags = sorted(set(system_tags + existing_tags))

    # Update data with merged tags
    if all_tags:
        data["_tags"] = {"list": all_tags}

    return data


def _escape_braces(data: dict) -> dict:
    """Keep text such as `{{a,b},c}` from being read as template code."""
    # cookiecutter copies a key that starts with an underscore as it is
    return {
        key: re.sub(r"\{[{%#]", lambda opening: f"{{{{ '{opening[0]}' }}}}", value)
        if isinstance(value, str) and not key.startswith("_")
        else value
        for key, value in data.items()
    }


def generate_from_template(data: dict, template_dir: Path, output_dir: Path) -> None:
    """Generate problem files using cookiecutter template."""
    try:
        # Merge tags before generating
        data = merge_tags(data)

        with tempfile.TemporaryDirectory() as temp_dir:
            # pip compiles the installed template, and cookiecutter would copy its __pycache__.
            clean_template = Path(temp_dir) / template_dir.name
            shutil.copytree(
                template_dir,
                clean_template,
                ignore=shutil.ignore_patterns("json", "__pycache__"),
            )
            cookiecutter(
                str(clean_template),
                extra_context=_escape_braces(data),
                no_input=True,
                overwrite_if_exists=True,
                output_dir=str(output_dir),
            )
        problem_name = data.get("problem_name", "unknown")
        typer.echo(f"✅ Generated problem: {problem_name}")
    except Exception as e:
        typer.echo(f"Error generating template: {e}", err=True)
        raise typer.Exit(1) from None


def generate_problem(
    json_path: Path, template_dir: Path, output_dir: Path, force: bool = False
) -> None:
    data = load_json_data(json_path)
    problem_name = data.get("problem_name", "unknown")
    validate_problem_name(problem_name)
    check_problem_exists(problem_name, output_dir, force)
    generate_from_template(data, template_dir, output_dir)
