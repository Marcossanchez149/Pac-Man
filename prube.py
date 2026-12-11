from mazegenerator import MazeGenerator
from butons import Buttons as but
from mlx import Mlx
from mlx_py import FlatCanvas, MlxPy
from cells import Maze, CELL_SIZE
from player import Player
from functools import partial

hola = MazeGenerator(perfect=True, seed=42)
player: Player = None
male: MlxPy = None
canva = None


def loop(player: Player, canva: FlatCanvas, male: MlxPy, mlx_param: Mlx) -> None:
    if but.BUTTON_SCAPE.value in male.pressed_keys:
        male.close_window()
        mlx_param.mlx_loop_exit(mlx_param.mlx_ptr)
        return
    drawer(player, canva, male)


def drawer(player: Player, canva: FlatCanvas, male: MlxPy) -> None:
    """
    Draws the player on the canvas with specified colors.
    """
    canva.fill_all(len(hola.maze[0]) * CELL_SIZE, len(hola.maze) * CELL_SIZE, (0, 0, 0, 255))
    player.draw(canva, (0, 255, 255, 255), (0, 0, 0, 255))
    male.mlx_put_image_to_window(0)


hola2 = []
adios = "0123456789ABCDEF"
for v in hola.maze:
    lis = []
    for n in v:
        lis.append(adios[n])
    hola2.append(lis)
maz = Maze(hola.maze)
male: MlxPy = MlxPy()
male.new_window(
    "Pruebas", len(hola.maze[0]) * CELL_SIZE, len(hola.maze) * CELL_SIZE, 0, 0)
canva = male.flat_canvas
player = Player(
    pos_x=100,
    pos_y=100,
    ubication=maz.cells[1][1],
    next_spot=maz.cells[1][2],
    directions_u_d=0,
    directions_l_r=0,
    cels_size=CELL_SIZE,   # <- tamaño de una celda
    speed=1
)
holas = partial(loop, player, canva, male)
male.load_window_3d(holas)
