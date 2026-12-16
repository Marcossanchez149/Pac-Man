#!/usr/bin/env python3
from mlx_py import FlatCanvas, MlxPy

CELL_SIZE = 60
WALL_THICKNESS = 6
male: MlxPy = None


class Coin:
    def __init__(self, cell: tuple[int, int]):
        half = CELL_SIZE // 2
        self.pos_x = cell[0] * CELL_SIZE + half
        self.pos_y = cell[1] * CELL_SIZE + half
        self.special = False


class Cell:

    acces: bool = True
    west: bool = False
    sur: bool = False
    nort: bool = False
    est: bool = False

    def __init__(self, value: int, post_x: int, post_y: int):
        self.x = post_x
        self.y = post_y
        if value - 8 >= 0:
            value -= 8
            self.west = True
        if value - 4 >= 0:
            value -= 4
            self.sur = True
        if value - 2 >= 0:
            value -= 2
            self.est = True
        if value - 1 >= 0:
            value -= 1
            self.nort = True
        if self.est and self.west and self.nort and self.sur:
            self.acces = False
        if self.acces:
            self.coin = Coin((self.x, self.y))
        else:
            self.coin = None


class Maze():

    cells: list[list[Cell]]

    def __init__(self, cels: list[list[int]]):
        self.cells = []
        for y, row in enumerate(cels):
            aux: list[Cell] = []
            for x, cell in enumerate(row):
                cel = Cell(cell, x,  y)
                if (x == 0 or y == 0 or
                   x == (len(row) - 1) or
                   y == (len(cels) - 1)):
                    cel.coin.special = True
                aux.append(cel)
            self.cells.append(aux)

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
                # if cell.coin is not None:
                    # cell.coin.draw(canvas, (205, 205, 0, 255))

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
