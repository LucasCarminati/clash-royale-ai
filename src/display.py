"""Text formatting of the game state for the terminal."""

from src.constants import (
    ELIXIR_SCALE,
    MATCH_DURATION_TICKS,
    MAX_ELIXIR,
    TICKS_PER_SECOND,
    TILE_SIZE,
)
from src.models.game_state import PlayerState, TowerState, UnitState, GameState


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


def format_player(player: PlayerState) -> str:
    """Return one line with the player's elixir, hand and next card."""
    hand = ", ".join(player.hand)
    return f"{player.owner.value:<6}elixir {format_elixir(player.elixir)}  hand: {hand}  next: {player.next_card}"


def format_unit(unit: UnitState) -> str:
    """Return one aligned line with the unit id, owner, name, hit points and position."""
    unit_id = f"#{unit.unit_id}"
    x = unit.position.x / TILE_SIZE
    y = unit.position.y / TILE_SIZE
    return f"{unit_id:<4}{unit.owner.value:<6}{unit.name:<11}{unit.hp}/{unit.max_hp}  at ({x:.1f}, {y:.1f})"


def format_state(state: GameState) -> str:
    """Return the whole match state as text for the terminal."""
    lines = [
        f"Clash Royale AI Agent | tick {state.tick} | time {format_time(state.tick)}", 
        "",
        "Players",
    ]
    for player in state.players.values():
        lines.append(f"  {format_player(player)}")
    lines.append("")
    lines.append("Towers")
    for tower in state.towers:
        lines.append(f"  {format_tower(tower)}")
    lines.append("")
    lines.append("Units")
    for unit in state.units:
        lines.append(f"  {format_unit(unit)}")
    if not state.units:
        lines.append("  none")
    return "\n".join(lines)

