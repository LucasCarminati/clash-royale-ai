"""Text formatting of the game state for the terminal."""

from src.constants import (
    ELIXIR_SCALE,
    MATCH_DURATION_TICKS,
    MAX_ELIXIR,
    TICKS_PER_SECOND,
)
from src.models.game_state import TowerState


def format_time(tick: int) -> str:
    """Return the remaining regular time as M:SS."""
    remaining_ticks = MATCH_DURATION_TICKS - tick
    remaining_seconds = remaining_ticks // TICKS_PER_SECOND
    minutes, seconds = divmod(remaining_seconds, 60)
    return f"{minutes}:{seconds:02d}"


def format_elixir(elixir: int) -> str:
    """Return the elixir in whole units over the maximum, like 7/10."""
    current = elixir // ELIXIR_SCALE
    maximum = MAX_ELIXIR // ELIXIR_SCALE
    return f"{current}/{maximum}"


def format_tower(tower: TowerState) -> str:
    """Return one aligned line with the tower owner, kind and hit points."""
    label = f"{tower.owner.value:<6}{tower.kind.value:<10}"
    if tower.is_destroyed:
        return f"{label}destroyed"
    return f"{label}{tower.hp}/{tower.max_hp}"