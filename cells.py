#!/usr/bin/env python3
from time import sleep
from typing import Any
from mazegenerator import MazeGenerator
from mlx_py import FlatCanvas, MlxPy
from butons import Buttons as but
from mlx import Mlx

CELL_SIZE = 80
WALL_THICKNESS = 8
male: MlxPy = None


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


class Maze():

    cells: list[list[Cell]]

    def __init__(self, cels: list[list[int]]):
        self.cells = []
        for y, row in enumerate(cels):
            aux: list[Cell] = []
            for x, cell in enumerate(row):
                aux.append(Cell(cell, x,  y))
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
        canvas.draw_rectangle(origin_x + x, origin_y + y, w, h, color)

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
        canvas.draw_sect(origin_x + x, origin_y + y, t - 2, start, end, color,
                         1)


def __key_how(key: int, mlx_param: Mlx) -> None:
    """
    Processes key release hooks caught from the window manager backend,
    driving color palette adjustments, validation reloads, and animation
    rendering loops.

    Args:
        key (int): The integer value mapping to the keycode pressed.
        mlx_param (Mlx): Root environment reference parameters.
    """
    if key == but.BUTTON_SCAPE.value:
        male.close_window()
        mlx_param.mlx_loop_exit(
            mlx_param.mlx_ptr
        )


hola = MazeGenerator(perfect=True, seed=42)
hola2 = []
adios = "0123456789ABCDEF"
for v in hola.maze:
    lis = []
    for n in v:
        lis.append(adios[n])
    hola2.append(lis)
maz = Maze(hola.maze)
male = MlxPy()
male.new_window(
    "Pruebas", len(hola.maze[0]) * CELL_SIZE, len(hola.maze) * CELL_SIZE, 0, 0)
canva: FlatCanvas = male.flat_canvas
maz.draw_cels(canva, (255, 255, 255, 255))
male.load_window(__key_how, Any)
