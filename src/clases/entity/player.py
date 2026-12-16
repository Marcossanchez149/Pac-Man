from src.clases.visual.cells import Cell
from time import monotonic
from src.clases.entity.entity import Entity
from mlx_py import FlatCanvas
from src.clases.entity.maze import Maze


class Player(Entity):

    MOUTH_SPEED = 90
    MAX_MOUTH = 45

    grade: int = 0
    progres: int = 10
    animation: int = 10

    def __init__(
            self,
            ubication: Cell,
            next_spot: Cell | None,
            directions_u_d: int,
            directions_l_r: int,
            cels_size: int,
            speed: int,
            maze: Maze
            ) -> None:
        self.left: bool = False
        self.right: bool = False
        self.up: bool = False
        self.directions_l_r = 0
        self.directions_u_d = 0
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
        if self.alaiv:
            if self.left:
                self.directions_l_r = -1
                self.directions_u_d = 0
                self.grade = 180
            elif self.right:
                self.directions_l_r = 1
                self.directions_u_d = 0
                self.grade = 0
            elif self.up:
                self.directions_l_r = 0
                self.directions_u_d = -1
                self.grade = 90
            elif self.down:
                self.directions_l_r = 0
                self.directions_u_d = 1
                self.grade = 270
            if not (self.directions_l_r == 0 and self.directions_u_d == 0):
                self.next_spot = super()._neighbor(
                    self.ubication, self.directions_l_r, self.directions_u_d)
            if self.verif_wall_hit_box():
                self.pos_x += self.directions_l_r * self.speed
                self.pos_y += self.directions_u_d * self.speed
                self.ubication = self.maze.cells[
                    self.pos_y // self.size][self.pos_x // self.size]
                self.touch_coin()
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
        # canvas.draw_rectangle(
        #     self.ubication.x * self.size,
        #     self.ubication.y * self.size,
        #     self.size,
        #     self.size,
        #     (255, 0, 255, 255)
        # )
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
        delta = (now - self.last_tick) * self.MOUTH_SPEED
        self.last_tick = now
        self.progres += self.animation * delta / 5
        if self.progres >= self.MAX_MOUTH:
            self.progres = self.MAX_MOUTH
            self.animation = -10
        elif self.progres <= 0:
            self.progres = 0
            self.animation = 10

    def increment_dead_progres(self) -> None:
        now = monotonic()
        delta = (now - self.last_tick) * self.MOUTH_SPEED
        self.last_tick = now
        self.progres = min(180, self.progres + abs(self.animation) * delta / 5)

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
        y = self.pos_y + self.directions_u_d * self.speed
        x = self.pos_x + self.directions_l_r * self.speed
        if x < 0 or y < 0:
            return False
        if (x > (len(self.maze.cells[0]) * self.size - 1) or
           y > (len(self.maze.cells) * self.size - 1)):
            return False
        cell = self.maze.cells[y // self.size][x // self.size]
        # lis = self.maze.find_neighbor(cell)
        return True

    def touch_coin(self) -> None:
        print("a")
