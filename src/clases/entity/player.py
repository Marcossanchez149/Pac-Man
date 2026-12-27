from ..visual import Hitbox, Maze, Cell
from time import monotonic
from .entity import Entity
from mlx_py import FlatCanvas


class Player(Entity):

    MOUTH_SPEED = 60
    MAX_MOUTH = 45

    grade: int = 0
    progres: int = 10
    animation: int = 10

    def __init__(
            self,
            ubication: Cell,
            cels_size: int,
            maze: Maze,
            speed: int = 3,
            next_spot: Cell | None = None,
            directions_u_d: int = 0,
            directions_l_r: int = 0,
            ) -> None:
        self.left: bool = False
        self.right: bool = False
        self.up: bool = False
        self.down: bool = False
        self.last_tick: float = monotonic()
        self.size = cels_size
        half = cels_size // 2
        self.radius: int = half - int(cels_size * 0.2)
        self.alaiv = True
        super().__init__(
            ubication=ubication,
            next_spot=next_spot,
            directions_u_d=directions_u_d,
            directions_l_r=directions_l_r,
            cels_size=cels_size,
            speed=speed,
            maze=maze
        )
        self.create_hit_box()

    def create_hit_box(self) -> None:
        self.hit_box = Hitbox(
            self.pos_x, self.pos_y, self.radius, tipe="circle")

    def stay_alive(self) -> None:
        self.grade = 0
        self.progres = 10
        self.animation = 10
        self.alaiv = True
        super().stay_alive()

    def __move_dir(self, pos: int) -> None:
        names = ["left", "right", "up", "down"]
        for i, name in enumerate(names):
            if i == pos:
                setattr(self, name, True)
            else:
                setattr(self, name, False)

    def move_left(self) -> None:
        self.__move_dir(0)

    def move_right(self) -> None:
        self.__move_dir(1)

    def move_up(self) -> None:
        self.__move_dir(2)

    def move_down(self) -> None:
        self.__move_dir(3)

    def move(self) -> None:
        center_y = self.pos_y - (self.size / 2)
        center_x = self.pos_x - (self.size / 2)
        if self.alaiv:
            if self.left and center_y % self.size == 0:
                self.directions_l_r = -1
                self.directions_u_d = 0
                self.grade = 180
            elif self.right and center_y % self.size == 0:
                self.directions_l_r = 1
                self.directions_u_d = 0
                self.grade = 0
            elif self.up and center_x % self.size == 0:
                self.directions_l_r = 0
                self.directions_u_d = -1
                self.grade = 90
            elif self.down and center_x % self.size == 0:
                self.directions_l_r = 0
                self.directions_u_d = 1
                self.grade = 270
            if self.verif_wall_hit_box():
                x = min(abs(self.pos_x - self.ubication.x),
                        abs(self.directions_l_r * self.speed))
                y = min(abs(self.pos_y - self.ubication.y),
                        abs(self.directions_u_d * self.speed))
                self.pos_x += x * self.directions_l_r
                self.pos_y += y * self.directions_u_d
                self.ubication = self.maze.cells[
                    self.pos_y // self.size][self.pos_x // self.size]
                self.create_hit_box()
            else:
                self.directions_l_r = 0
                self.directions_u_d = 0

    def draw(self, canvas: FlatCanvas,
             color: tuple[int, int, int, int],
             color_background: tuple[int, int, int, int]) -> None:
        canvas.draw_circle(
            color=color,
            center_x=self.pos_x,
            center_y=self.pos_y,
            radius=self.radius,
            long=1,
        )
        if self.progres > 0:
            canvas.draw_sect(
                color=color_background,
                center_x=self.pos_x,
                center_y=self.pos_y,
                radius=self.radius,
                long=1,
                start_deg=self.get_start_deg(),
                end_deg=self.get_end_deg()
            )
        if self.alaiv:
            if (not (self.directions_l_r == 0 and self.directions_u_d == 0) and
               self.verif_wall()):
                self.increment_progres()
        else:
            self.increment_dead_progres()

    def get_start_deg(self) -> int:
        start_deg = self.grade - self.progres
        return start_deg + 360 if start_deg < 0 else start_deg

    def get_end_deg(self) -> int:
        end_deg = self.grade + self.progres
        return end_deg if end_deg < 360 else end_deg - 360

    def increment_progres(self) -> None:
        now = monotonic()
        delta = (now - self.last_tick) * self.MOUTH_SPEED * self.speed
        self.last_tick = now
        self.progres += int(self.animation * delta / 5)
        if self.progres >= self.MAX_MOUTH:
            self.progres = self.MAX_MOUTH
            self.animation = -10
        elif self.progres <= 0:
            self.progres = 0
            self.animation = 10

    def increment_dead_progres(self) -> None:
        now = monotonic()
        delta = (now - self.last_tick) * self.MOUTH_SPEED * self.speed
        self.last_tick = now
        self.progres = int(
            min(180, self.progres + abs(self.animation) * delta / 5))

    def verif_wall(self) -> bool:
        if self.directions_l_r == -1:
            wall = self.ubication.west
        elif self.directions_l_r == 1:
            wall = self.ubication.est
        elif self.directions_u_d == -1:
            wall = self.ubication.nort
        elif self.directions_u_d == 1:
            wall = self.ubication.sur
        else:
            wall = False
        return not wall

    def verif_wall_hit_box(self) -> bool:
        center_y = self.pos_y - (self.size / 2)
        center_x = self.pos_x - (self.size / 2)
        if center_x % self.size == 0 and center_y % self.size == 0:
            if self.directions_u_d == -1:
                wall = not self.ubication.nort
            elif self.directions_u_d == 1:
                wall = not self.ubication.sur
            elif self.directions_l_r == -1:
                wall = not self.ubication.west
            elif self.directions_l_r == 1:
                wall = not self.ubication.est
            else:
                wall = True
        else:
            wall = True
        return wall

    @staticmethod
    def create_player(maz: Maze, cell_size: int) -> "Player":
        found: Cell | None = None
        for n in maz.cells:
            for i in n:
                if i.palyer:
                    found = i
        if found is not None:
            return Player(
                ubication=found,
                cels_size=cell_size,
                maze=maz,
            )
        raise ValueError("not Found midel")
