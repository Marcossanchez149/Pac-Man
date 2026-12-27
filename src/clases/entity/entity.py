from abc import ABC
from ..visual.cells import Cell
from ..visual.cells import Maze


class Entity(ABC):
    pos_x: int
    pos_y: int
    ubication: Cell
    next_spot: Cell | None
    spawn: Cell
    directions_u_d: int
    directions_l_r: int
    cels_size: int
    speed: int

    def __init__(
            self,
            ubication: Cell,
            next_spot: Cell | None,
            directions_u_d: int,
            directions_l_r: int,
            cels_size: int,
            speed: int,
            maze: Maze
            ) -> None:
        self.cels_size = cels_size
        half = cels_size // 2
        self.ubication = ubication
        self.pos_x = ubication.x * cels_size + half
        self.pos_y = ubication.y * cels_size + half
        self.next_spot = next_spot
        self.spawn = ubication
        self.directions_u_d = directions_u_d
        self.directions_l_r = directions_l_r
        self.speed = speed
        self.maze = maze

    @staticmethod
    def __move_step(pos: int, target: int, sp_di: int) -> int:
        new = pos + sp_di
        if sp_di > 0:
            return min(new, target)
        return max(new, target)

    def stay_alive(self) -> None:
        half = self.cels_size // 2
        self.pos_x = self.spawn.x * self.cels_size + half
        self.pos_y = self.ubication.y * self.cels_size + half
        self.ubication = self.spawn
        self.next_spot = None

    def _neighbor(self, cell: Cell, dx: int, dy: int) -> Cell | None:
        y, x = cell.y + dy, cell.x + dx
        if 0 <= y < len(self.maze.cells) and 0 <= x < len(self.maze.cells[y]):
            return self.maze.cells[y][x]
        return None

    def move(self) -> None:
        if self.directions_u_d != 0:
            self.__move_vertical()
        else:
            self.__move_orizontal()

    def __move_vertical(self) -> None:
        half = self.cels_size // 2
        if self.directions_u_d == -1:
            wall = self.ubication.nort
        elif self.directions_u_d == 1:
            wall = self.ubication.sur
        else:
            wall = True
        if not wall:
            self.pos_y = self.__move_step(
                self.pos_y,
                self.next_spot.y * self.cels_size + (half),
                self.speed * self.directions_u_d)
            if self.pos_y == self.next_spot.y * self.cels_size + (half):
                self.ubication = self.next_spot
                self.next_spot = self._neighbor(
                    self.ubication, self.directions_l_r, self.directions_u_d)

    def __move_orizontal(self) -> None:
        half = self.cels_size // 2
        if self.directions_l_r == -1:
            wall = self.ubication.west
        elif self.directions_l_r == 1:
            wall = self.ubication.est
        else:
            wall = True
        if not wall:
            self.pos_x = self.__move_step(
                self.pos_x,
                self.next_spot.x * self.cels_size + (half),
                self.speed * self.directions_l_r)
            if self.pos_x == self.next_spot.x * self.cels_size + (half):
                self.ubication = self.next_spot
                self.next_spot = self._neighbor(
                    self.ubication, self.directions_l_r, self.directions_u_d)
