from dataclasses import dataclass
from enum import Enum


class Owner(Enum):
    BLUE = "blue"
    RED = "red"


@dataclass(frozen=True)
class Position:
    """Position on the arena in thousandths of a tile (1 tile = 1000 units)."""
    x: int
    y: int