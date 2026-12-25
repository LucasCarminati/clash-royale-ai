from src.display import format_state

from src.models.game_state import (
    GameState,
    Owner,
    PlayerState,
    Position,
    TowerKind,
    TowerState,
    UnitState,
)


def build_sample_match() -> GameState:
    """Build a fictional match to show the state on the terminal."""
    towers = [
        TowerState(owner=Owner.BLUE, kind=TowerKind.KING, position=Position(9000, 3000), hp=4800, max_hp=4800),
        TowerState(owner=Owner.BLUE, kind=TowerKind.PRINCESS, position=Position(3500, 6500), hp=2100, max_hp=3000),
        TowerState(owner=Owner.BLUE, kind=TowerKind.PRINCESS, position=Position(14500, 6500), hp=3000, max_hp=3000),
        TowerState(owner=Owner.RED, kind=TowerKind.KING, position=Position(9000, 29000), hp=4800, max_hp=4800),
        TowerState(owner=Owner.RED, kind=TowerKind.PRINCESS, position=Position(3500, 25500), hp=0, max_hp=3000),
        TowerState(owner=Owner.RED, kind=TowerKind.PRINCESS, position=Position(14500, 25500), hp=1800, max_hp=3000),
    ]
    players = {
        Owner.BLUE: PlayerState(
            owner=Owner.BLUE,
            elixir=7000,
            hand=["knight", "archers", "fireball", "giant"],
            queue=["musketeer", "arrows", "minions", "valkyrie"],
        ),
        Owner.RED: PlayerState(
            owner=Owner.RED,
            elixir=4000,
            hand=["hog_rider", "zap", "valkyrie", "musketeer"],
            queue=["knight", "fireball", "skeletons", "ice_spirit"],
        ),
    }
    units = [
        UnitState(unit_id=1, owner=Owner.BLUE, name="knight", position=Position(4000, 14000), hp=1100, max_hp=1500),
        UnitState(unit_id=2, owner=Owner.RED, name="hog_rider", position=Position(14000, 17000), hp=1400, max_hp=1400),
    ]
    return GameState(tick=900, players=players, towers=towers, units=units)


if __name__ == "__main__":
    print(format_state(build_sample_match()))