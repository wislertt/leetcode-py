import typer

DIFFICULTIES = ("Easy", "Medium", "Hard")


def validate_difficulty(difficulty: str | None) -> str | None:
    if difficulty and difficulty.lower() not in {value.lower() for value in DIFFICULTIES}:
        typer.echo(
            f"Error: Unknown difficulty '{difficulty}'. Valid values: {', '.join(DIFFICULTIES)}",
            err=True,
        )
        raise typer.Exit(1)
    return difficulty
