from abc import ABC
from typing import Callable
from clases.visual.cells import Cell
from clases.entity.entity import Entity
from rutes import Rutes


class Ghost(Entity, ABC):

    def __init__(
            self,
            pos_x: int,
            pos_y: int,
            ubication: Cell,
            next_spot: Cell | None,
            directions_u_d: int,
            directions_l_r: int,
            color: str,
            cels_size: int,
            speed: int
            ) -> None:
        self.__color = color
        self.__rute: Callable[
            [tuple[int, int], tuple[int, int]], list[Cell]
            ] = Rutes().rutes.get(color)
        super().__init__(
            pos_x=pos_x,
            pos_y=pos_y,
            ubication=ubication,
            next_spot=next_spot,
            directions_u_d=directions_u_d,
            directions_l_r=directions_l_r,
            cels_size=cels_size,
            speed=speed
        )

    def move(self) -> None:
        super().move()
