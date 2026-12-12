import copy
from dataclasses import dataclass, field
from enum import Enum


class Owner(Enum):
    BLUE = "blue"
    RED = "red"


class TowerKind(Enum):
    KING = "king"
    PRINCESS = "princess"


@dataclass(frozen=True)
class Position:
    """Position on the arena in thousandths of a tile (1 tile = 1000 units)."""
    x: int
    y: int


@dataclass
class TowerState:
    """A tower on the arena and its current hit points."""
    owner: Owner
    kind: TowerKind
    position: Position
    hp: int
    max_hp: int

    @property
    def is_destroyed(self) -> bool:
        return self.hp <= 0


@dataclass
class UnitState:
    """A troop on the arena."""
    unit_id: int
    owner: Owner
    name: str
    position: Position
    hp: int
    max_hp: int

    @property
    def is_dead(self) -> bool:
        return self.hp <= 0


@dataclass
class PlayerState:
    """Everything one side owns: elixir, hand and card cycle."""
    owner: Owner
    elixir: int
    hand: list[str]
    queue: list[str]

    @property
    def next_card(self) -> str:
        return self.queue[0]


@dataclass
class GameState:
    """The full state of a match at one tick."""
    tick: int
    players: dict[Owner, PlayerState]
    towers: list[TowerState]
    units: list[UnitState] = field(default_factory=list)

    def clone(self) -> "GameState" : 
        """Return an independent copy of the state."""
        return copy.deepcopy(self)
