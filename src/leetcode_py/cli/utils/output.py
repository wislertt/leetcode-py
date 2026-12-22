import io
import sys


def replace_unencodable_output() -> None:
    """Print `?` on stdout for a character its encoding lacks, instead of raising."""
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(errors="replace")
