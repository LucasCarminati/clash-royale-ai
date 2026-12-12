"""Text formatting of the game state for the terminal."""

from src.constants import MATCH_DURATION_TICKS, TICKS_PER_SECOND


def format_time(tick: int) -> str:
    """Return the remaining regular time as M:SS."""
    remaining_ticks = MATCH_DURATION_TICKS - tick
    remaining_seconds = remaining_ticks // TICKS_PER_SECOND
    minutes, seconds = divmod(remaining_seconds, 60)
    return f"{minutes}:{seconds:02d}"

