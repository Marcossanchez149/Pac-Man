#!/usr/bin/env python3
from mazegenerator import MazeGenerator
from mlx_py import FlatCanvas

CELL_SIZE = 20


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

    def draw_cels(
            self,
            canvas: FlatCanvas,
            color: tuple[int, int, int, int]
    ) -> None:
        origin_x = self.x * CELL_SIZE
        origin_y = self.y * CELL_SIZE
        if self.nort:
            canvas.draw_rectangle(
                origin_x,
                origin_y,
                self.CELL_SIZE,
                self.WALL_THICKNESS,
                color
            )
        if self.west:
            canvas.draw_rectangle(
                origin_x,
                origin_y,
                self.WALL_THICKNESS,
                self.CELL_SIZE,
                color
            )
        if self.south:
            canvas.draw_rectangle(
                origin_x,
                origin_y + self.CELL_SIZE - self.WALL_THICKNESS,
                self.CELL_SIZE,
                self.WALL_THICKNESS,
                color
            )
        if self.east:
            canvas.draw_rectangle(
                origin_x + self.CELL_SIZE - self.WALL_THICKNESS,
                origin_y,
                self.WALL_THICKNESS,
                self.CELL_SIZE,
                color
            )


class Maze():

    cells: list[list[Cell]]

    def __init__(self, cels: list[list[int]]):
        self.cells = []
        for y, row in enumerate(cels):
            aux: list[Cell] = []
            for x, cell in enumerate(row):
                aux.append(Cell(cell, x,  y))
            self.cells.append(aux)


hola = MazeGenerator(perfect=True, seed=42)
hola2 = []
adios = "0123456789ABCDEF"
for v in hola.maze:
    lis = []
    for n in v:
        lis.append(adios[n])
    hola2.append(lis)
maz = Maze(hola.maze)
print(*[["T" if x.nort else "F" for x in row] for row in maz.cells], sep="\n")
print("\n\n")
print(*hola2, sep="\n")
