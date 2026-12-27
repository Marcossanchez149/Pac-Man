from .entity.player import Player
from mazegenerator import MazeGenerator
from .visual import CELL_SIZE, Maze, Cell


def create_party() -> tuple[Maze, Player]:
    cells = MazeGenerator(perfect=False)
    maze = Maze(cells.maze)
    player = __create_player(maze, CELL_SIZE)
    return maze, player


def __create_player(maz: Maze, cell_size: int) -> "Player":
    found: Cell | None = None
    for n in maz.cells:
        for i in n:
            if i.palyer:
                found = i
    if found is not None:
        return Player(
            ubication=found,
            cels_size=cell_size,
            maze=maz,
        )
    raise ValueError("not Found midel")
