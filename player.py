from cells import Cell
from entity import Entity
from mlx_py import FlatCanvas


class Player(Entity):

    grade: int = 0
    progres: int = 0
    animation: int = 5

    def __init__(
            self,
            pos_x: int,
            pos_y: int,
            ubication: Cell,
            next_spot: Cell | None,
            directions_u_d: int,
            directions_l_r: int,
            cels_size: int,
            speed: int
            ) -> None:
        self.left: bool = False
        self.right: bool = False
        self.up: bool = False
        self.down: bool = False
        super().__init__(
            pos_x=pos_x,
            pos_y=pos_y,
            ubication=ubication,
            next_spot=next_spot,
            directions_u_d=directions_u_d,
            directions_l_r=directions_l_r,
            cels_size=cels_size,
            speed=speed
        )

    def move(self) -> None:
        if self.left:
            self.directions_l_r = -1
            self.directions_u_d = 0
        elif self.right:
            self.directions_l_r = 1
            self.directions_u_d = 0
        elif self.up:
            self.directions_l_r = 0
            self.directions_u_d = -1
        elif self.down:
            self.directions_l_r = 0
            self.directions_u_d = 1
        else:
            self.directions_l_r = 0
            self.directions_u_d = 0
        if self.directions_l_r != 0 and self.directions_u_d != 0:
            super().move()

    def draw(self, canvas: FlatCanvas,
             color: tuple[int, int, int, int],
             color_background: tuple[int, int, int, int]) -> None:
        canvas.draw_circle(
            color=color,
            center_x=self.pos_x + (self.cels_size // 2),
            center_y=self.pos_y + (self.cels_size // 2),
            radius=(self.cels_size // 2) - int(self.cels_size * 0.2),
            long=1,
        )
        canvas.draw_sect(
            color=color_background,
            center_x=self.pos_x + (self.cels_size // 2),
            center_y=self.pos_y + (self.cels_size // 2),
            radius=(self.cels_size // 2) - int(self.cels_size * 0.2),
            long=1,
            start_deg=self.get_start_deg(),
            end_deg=self.get_end_deg()
        )
        if True:
            self.increment_progres()

    def get_start_deg(self) -> int:
        return self.grade - self.progres

    def get_end_deg(self) -> int:
        return self.grade + self.progres

    def increment_progres(self) -> None:
        if self.progres < 30:
            self.animation = -5
        elif self.progres >= 0:
            self.animation = 5
        self.progres += self.animation
