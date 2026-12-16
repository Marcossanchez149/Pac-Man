
CELL_SIZE = 60


class Coin:
    def __init__(self, cell: tuple[int, int]):
        half = CELL_SIZE // 2
        self.pos_x = cell[0] * CELL_SIZE + half
        self.pos_y = cell[1] * CELL_SIZE + half
        self.special = False
