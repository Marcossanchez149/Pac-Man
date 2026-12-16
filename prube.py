from mazegenerator import MazeGenerator
from src.clases.visual.butons import Buttons as but
from mlx import Mlx
from mlx_py import FlatCanvas, MlxPy
from src.clases.visual.cells import Maze, CELL_SIZE, Cell
from src.clases.entity.player import Player
from src.clases.entity.ghost import Ghost
from functools import partial

hola = MazeGenerator(perfect=False)
player: Player = None
male: MlxPy = None
canva = None


def is_center(th_pos: tuple[int, int], pos: Cell) -> bool:
    half = CELL_SIZE // 2
    one = CELL_SIZE
    if pos is None:
        return False
    return th_pos == (pos.x * one + half, pos.y * one + half)


def loop(player: Player, canva: FlatCanvas, male: MlxPy, maze: Maze,
         mlx_param: Mlx) -> None:
    if but.BUTTON_SCAPE.value in male.pressed_keys:
        male.close_window()
        mlx_param.mlx_loop_exit(mlx_param.mlx_ptr)
        return
    if but.BUTTON_UP.value in male.pressed_keys:
        player.move_up()
    elif but.BUTTON_DOWN.value in male.pressed_keys:
        player.move_down()
    elif but.BUTTON_LEFT.value in male.pressed_keys:
        player.move_left()
    elif but.BUTTON_RIGHT.value in male.pressed_keys:
        player.move_right()
    drawer(player, canva, male, maze)


def drawer(player: Player, canva: FlatCanvas, male: MlxPy, maze: Maze) -> None:
    """
    Draws the player on the canvas with specified colors.
    """
    canva.fill_all(len(hola.maze[0]) * CELL_SIZE, len(hola.maze) * CELL_SIZE,
                   (0, 0, 0, 255))
    maze.draw_cels(canva, (255, 255, 255, 255))
    player.move()
    player.draw(canva, (0, 255, 255, 255), (0, 0, 0, 255))
    ghost.draw(canva, (0, 255, 255, 255), (0, 0, 0, 255))
    male.mlx_put_image_to_window(0)


print(*hola.maze, sep="\n")
maz = Maze(hola.maze)
male: MlxPy = MlxPy()
male.new_window(
    "Pruebas", len(hola.maze[0]) * CELL_SIZE, len(hola.maze) * CELL_SIZE, 0, 0)
canva = male.flat_canvas
player = Player(
    ubication=maz.cells[0][0],
    next_spot=None,
    directions_u_d=0,
    directions_l_r=0,
    cels_size=CELL_SIZE,
    maze=maz,
    speed=3
)
ghost = Ghost(
    ubication=maz.cells[2][3],
    next_spot=None,
    directions_u_d=0,
    directions_l_r=0,
    cels_size=CELL_SIZE,
    color="Red",
    maze=maz,
    speed=3)
# player.alaiv = False
holas = partial(loop, player, canva, male, maz)
male.load_window_3d(holas)
