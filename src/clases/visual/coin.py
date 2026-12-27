from .hit_box import Hitbox
from mlx_py import FlatCanvas
from src.points import score


CELL_SIZE = 60


class Coin:
    def __init__(self, cell: tuple[int, int], special: bool):
        half = CELL_SIZE // 2
        self.pos_x = cell[0] * CELL_SIZE + half
        self.pos_y = cell[1] * CELL_SIZE + half
        self.special = special
        self._touch = False
        self.radio = int(half * (0.40 if special else 0.25))
        self.hit_box = Hitbox(
            self.pos_x, self.pos_y, self.radio, tipe="circle")

    def draw(self, canva: FlatCanvas,
             color: tuple[int, int, int, int]) -> None:
        if not self._touch:
            canva.draw_circle(
                self.pos_x,
                self.pos_y,
                self.radio,
                color,
                1
            )

    def action(self) -> None:
        print("antes:", self.special, score.score)
        self._touch = True
        if self.special:
            pass
        else:
            score.score += 5
        print("después:", score.score)
