from mazegenerator import MazeGenerator
from mlx import Mlx
from mlx_py import FlatCanvas, MlxPy
from src.clases.visual import Maze, CELL_SIZE, Cell
from src.clases.visual import Buttons as but
from src.clases.entity.player import Player
from functools import partial

hola = MazeGenerator(perfect=False)
player: Player | None = None
male: MlxPy | None = None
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


def eat_coin(player: Player) -> None:
    coin = player.ubication.coin
    if coin is not None and not coin._touch:
        if coin.hit_box.verif_touch(player.hit_box):
            coin.action()


def drawer(player: Player, canva: FlatCanvas, male: MlxPy, maze: Maze) -> None:
    """
    Draws the player on the canvas with specified colors.
    """
    canva.fill_all(len(hola.maze[0]) * CELL_SIZE, len(hola.maze) * CELL_SIZE,
                   (0, 0, 0, 255))
    player.move()
    eat_coin(player)
    maze.draw_cels(canva, (255, 255, 255, 255))
    player.draw(canva, (0, 255, 255, 255), (0, 0, 0, 255))
    male.mlx_put_image_to_window(0)


def main() -> None:
    maz = Maze(hola.maze)
    male: MlxPy = MlxPy()
    if male is not None:
        male.new_window(
            "Pruebas",
            len(hola.maze[0]) * CELL_SIZE,
            len(hola.maze) * CELL_SIZE,
            0, 0)
        canva = male.flat_canvas
        player = Player.create_player(maz, CELL_SIZE)
        # player.alaiv = False
        if player is not None:
            holas = partial(loop, player, canva, male, maz)
        male.load_window_3d(holas)


if __name__ == "__main__":
    main()
