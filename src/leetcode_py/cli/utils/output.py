import io
import sys


def replace_unencodable_output() -> None:
    """Print `?` for a character the terminal's encoding lacks, instead of raising."""
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(errors="replace")
