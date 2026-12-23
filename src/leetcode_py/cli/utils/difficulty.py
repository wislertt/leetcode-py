import typer

DIFFICULTIES = ("Easy", "Medium", "Hard")


def validate_difficulty(ctx: typer.Context, difficulty: str | None) -> str | None:
    # Shell completion also runs callbacks, and an error here would print into the user's prompt.
    if ctx.resilient_parsing:
        return difficulty
    if difficulty and difficulty.lower() not in {value.lower() for value in DIFFICULTIES}:
        typer.echo(
            f"Error: Unknown difficulty '{difficulty}'. Valid values: {', '.join(DIFFICULTIES)}",
            err=True,
        )
        raise typer.Exit(1)
    return difficulty


def echo_no_match(difficulty: str, tag: str | None) -> None:
    tag_filter = f"tag '{tag}' and " if tag else ""
    typer.echo(f"No problems matched {tag_filter}difficulty '{difficulty}'", err=True)
