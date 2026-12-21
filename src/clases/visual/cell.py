from .coin import Coin


class Cell:

    acces: bool = True
    west: bool = False
    sur: bool = False
    nort: bool = False
    est: bool = False
    special: bool = False

    def __init__(self, value: int, post_x: int, post_y: int, special: bool):
        self.x = post_x
        self.y = post_y
        self.special = special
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
            self.coin = Coin((self.x, self.y), self.special)
        else:
            self.coin = None

    def generate_hit_box(self) -> None:
        pass
