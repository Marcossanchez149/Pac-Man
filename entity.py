from abc import ABC
from cells import Cell


class Entity(ABC):
    pos_x: int
    pos_y: int
    __ubication: Cell
    __next_spot: Cell
    __directions_u_d: int
    __directions_l_r: int
    __cels_size: int
    __speed: int

    def __init__(
            self,
            pos_x: int,
            pos_y: int,
            ubication: Cell,
            next_spot: Cell,
            directions_u_d: int,
            directions_l_r: int,
            cels_size: int,
            speed: int
            ) -> None:
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.ubication = ubication
        self.next_spot = next_spot
        self.directions_u_d = directions_u_d
        self.directions_l_r = directions_l_r
        self.cels_size = cels_size
        self.speed = speed

    def move(self) -> None:
        if self.directions_u_d != 0:
            self.__move_vertical()
        else:
            self.__move_orizontal()

    def __move_vertical(self) -> None:
        self.pos_y = min(
            self.next_spot.y * self.cels_size,
            self.pos_y + (self.speed * self.directions_u_d))

    def __move_orizontal(self) -> None:
        self.pos_x = min(
            self.next_spot.x * self.cels_size,
            self.pos_x + (self.speed * self.directions_l_r))
