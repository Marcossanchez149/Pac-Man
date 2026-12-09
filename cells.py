#!/usr/bin/env python3
from time import sleep
from typing import Any
from mazegenerator import MazeGenerator
from mlx_py import FlatCanvas, MlxPy

CELL_SIZE = 80
WALL_THICKNESS = 8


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
                origin_x = cell.x * CELL_SIZE
                origin_y = cell.y * CELL_SIZE
                if cell.nort:
                    canvas.draw_rectangle(
                        origin_x,
                        origin_y,
                        CELL_SIZE,
                        WALL_THICKNESS,
                        color
                    )
                if cell.west:
                    canvas.draw_rectangle(
                        origin_x,
                        origin_y,
                        WALL_THICKNESS,
                        CELL_SIZE,
                        color
                    )
                if cell.sur:
                    canvas.draw_rectangle(
                        origin_x,
                        origin_y + CELL_SIZE - WALL_THICKNESS,
                        CELL_SIZE,
                        WALL_THICKNESS,
                        color
                    )
                if cell.est:
                    canvas.draw_rectangle(
                        origin_x + CELL_SIZE - WALL_THICKNESS,
                        origin_y,
                        WALL_THICKNESS,
                        CELL_SIZE,
                        color
                    )
                if cell.west and cell.sur:
                    canvas.draw_sect(
                        origin_x,
                        origin_y + CELL_SIZE - WALL_THICKNESS,
                        WALL_THICKNESS,
                        180,
                        -90,
                        color,
                        1
                    )
                if cell.west and cell.nort:
                    canvas.draw_sect(
                        origin_x,
                        origin_y + CELL_SIZE - WALL_THICKNESS,
                        WALL_THICKNESS,
                        90,
                        180,
                        color,
                        1
                    )

                if cell.est and cell.sur:
                    canvas.draw_sect(
                        origin_x + CELL_SIZE - WALL_THICKNESS,
                        origin_y + CELL_SIZE - WALL_THICKNESS,
                        WALL_THICKNESS,
                        -90,
                        0,
                        color,
                        1
                    )
                if cell.est and cell.nort:
                    canvas.draw_sect(
                        origin_x + CELL_SIZE - WALL_THICKNESS,
                        origin_y + CELL_SIZE - WALL_THICKNESS,
                        WALL_THICKNESS,
                        0,
                        90,
                        color,
                        1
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
male.new_window("Pruebas", len(hola.maze[0]) * CELL_SIZE, len(hola.maze) * CELL_SIZE, 0, 0)
canva: FlatCanvas = male.flat_canvas
maz.draw_cels(canva, (255, 255, 255, 255))
male.load_window(Any, Any)
sleep(5)
male.mlx_clear_window()
