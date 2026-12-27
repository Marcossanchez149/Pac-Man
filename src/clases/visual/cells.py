#!/usr/bin/env python3
from mlx_py import FlatCanvas
from .cell import Cell

CELL_SIZE = 60
WALL_THICKNESS = 6


class Maze():

    cells: list[list[Cell]]

    def __init__(self, cels: list[list[int]]):
        self.cells = []
        len_row = 0
        len_cels = len(cels)
        for y, row in enumerate(cels):
            aux: list[Cell] = []
            special = False
            len_row = len(row)
            for x, cell in enumerate(row):
                special = (
                    x in (0, len_row - 1)
                    and y in (0, len_cels - 1)
                )
                cel = Cell(cell, x,  y, special)
                aux.append(cel)
            self.cells.append(aux)
        cen_x, cen_y = self.__foun_center(cels)
        self.cells[cen_y][cen_x].coin = None
        self.cells[cen_y][cen_x].palyer = True

    def __foun_center(self, cels: list[list[int]]) -> tuple[int, int]:
        center_x = (len(self.cells) - 1) / 2
        center_y = (len(self.cells[0]) - 1) / 2
        free_cells = [
            (x, y)
            for y, row in enumerate(cels)
            for x, cell in enumerate(row)
            if cell != 15
        ]
        return min(
            free_cells,
            key=lambda p: (p[0] - center_x) ** 2 + (p[1] - center_y) ** 2
        )

    def draw_cels(
        self,
        canvas: FlatCanvas,
        color: tuple[int, int, int, int]
    ) -> None:
        for row in self.cells:
            for cell in row:
                ox = cell.x * CELL_SIZE
                oy = cell.y * CELL_SIZE
                walls = {
                    "nort": cell.nort, "west": cell.west,
                    "sur": cell.sur, "est": cell.est,
                }
                for name, present in walls.items():
                    if present:
                        self.__drag_wall(canvas, color, ox, oy, name)
                for a, b in (("west", "sur"), ("west", "nort"),
                             ("est", "sur"), ("est", "nort")):
                    if walls[a] and walls[b]:
                        self.__draw_corner(canvas, color, ox, oy, a, b)
                if cell.coin is not None:
                    cell.coin.draw(canvas, (0, 150, 150, 255))

    def __drag_wall(
            self,
            canvas: FlatCanvas,
            color: tuple[int, int, int, int],
            origin_x: int,
            origin_y: int,
            first_border: str,
            ) -> None:
        if first_border == "nort":
            x, y, w, h = 0, 0, CELL_SIZE, WALL_THICKNESS
        elif first_border == "west":
            x, y, w, h = 0, 0, WALL_THICKNESS, CELL_SIZE
        elif first_border == "sur":
            x, y, w, h = (0, CELL_SIZE - WALL_THICKNESS, CELL_SIZE,
                          WALL_THICKNESS)
        elif first_border == "est":
            x, y, w, h = (CELL_SIZE - WALL_THICKNESS, 0, WALL_THICKNESS,
                          CELL_SIZE)
        else:
            return
        canvas.draw_rectangle(origin_x + x, origin_y + y, w, h, (color))

    def __draw_corner(
            self,
            canvas: FlatCanvas,
            color: tuple[int, int, int, int],
            origin_x: int,
            origin_y: int,
            first_border: str,
            other_border: str
            ) -> None:
        t = WALL_THICKNESS
        far = CELL_SIZE
        corners = {
            frozenset(("west", "sur")): (0, far - 1, 180, 270),
            frozenset(("west", "nort")): (0, -1, 90, 180),
            frozenset(("est", "sur")): (far, far - 1, 270, 360),
            frozenset(("est", "nort")): (far, -1, 0, 90),
        }
        data = corners.get(frozenset((first_border, other_border)))
        if data is None:
            return
        x, y, start, end = data
        canvas.draw_sect(origin_x + x, origin_y + y, t, start, end, color,
                         1)
