from dataclasses import dataclass
from typing import ClassVar


@dataclass(frozen=True)
class LevelConfig:
    """Immutable dimensions for a single game level.

    Attributes:
        width: Maze width in grid cells.
        height: Maze height in grid cells.
    """

    DEFAULT_SIZE: ClassVar[int] = 21
    MIN_SIZE: ClassVar[int] = 7
    MAX_SIZE: ClassVar[int] = 101

    width: int = DEFAULT_SIZE
    height: int = DEFAULT_SIZE
