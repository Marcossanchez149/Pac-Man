from abc import ABC
from typing import Callable
from src.clases.visual.cells import Cell
from src.clases.entity.entity import Entity
from src.clases.entity.player import Player
from src.clases.entity.maze import Maze
from rutes import Rutes
from mlx_py import FlatCanvas


class Ghost(Entity, ABC):

    def __init__(
            self,
            ubication: Cell,
            next_spot: Cell | None,
            directions_u_d: int,
            directions_l_r: int,
            color: str,
            cels_size: int,
            speed: int,
            maze: Maze
            ) -> None:
        self.__color = color
        self.size = cels_size
        self.__rute: Callable[
            [tuple[int, int], tuple[int, int]], list[Cell]
            ] = Rutes().rutes.get(color)
        super().__init__(
            ubication=ubication,
            next_spot=next_spot,
            directions_u_d=directions_u_d,
            directions_l_r=directions_l_r,
            cels_size=cels_size,
            speed=speed,
            maze=maze,
        )

    def chase(self, player: Player, grid: list[list[Cell]]) -> None:
        """Compute the next corridor step to chase the player.

        Should be called whenever the ghost reaches the center of a cell
        (next_spot is None or ubication == next_spot).

        Args:
            player: Active Player instance being pursued.
            grid: 2D maze grid of Cell objects.
        """
        start = (self.ubication.grid_x, self.ubication.grid_y)
        target = self._compute_chase_target(player, grid)
        path = self.__rute(start, target)

        if len(path) < 2:
            path = self.__rute(
                start, (player.ubication.grid_x, player.ubication.grid_y)
            )

        if len(path) >= 2:
            self._set_next_step(path[1])

    def _compute_chase_target(
        self,
        player: Player,
        grid: list[list[Cell]],
    ) -> tuple[int, int]:
        """Determine target (x, y) cell coordinates based on ghost color.

        Args:
            player: Active Player instance.
            grid: 2D maze grid used to clamp predicted coordinates.

        Returns:
            Valid (x, y) grid coordinates inside the maze bounds.
        """
        px = player.ubication.grid_x
        py = player.ubication.grid_y
        max_y = len(grid) - 1
        max_x = len(grid[0]) - 1 if max_y >= 0 else 0

        if self.__color == "pink":
            tx = max(0, min(max_x, px + player.directions_l_r * 3))
            ty = max(0, min(max_y, py + player.directions_u_d * 3))
            return (tx, ty)

        if self.__color == "cyan":
            tx = max(0, min(max_x, px - player.directions_l_r * 2))
            ty = max(0, min(max_y, py - player.directions_u_d * 2))
            return (tx, ty)

        if self.__color == "orange":
            dist = abs(self.ubication.grid_x - px) + abs(
                self.ubication.grid_y - py
            )
            if dist <= 6:
                return self.__home_corner

        return (px, py)

    def _set_next_step(self, target_cell: Cell) -> None:
        """Update next_spot and directional vectors toward an adjacent cell.

        Args:
            target_cell: Immediate neighboring Cell to move into.
        """
        self.next_spot = target_cell
        self.directions_l_r = target_cell.grid_x - self.ubication.grid_x
        self.directions_u_d = target_cell.grid_y - self.ubication.grid_y

    def move(self) -> None:
        """Advance ghost position one frame along its current direction."""
        super().move()

    def draw(
        self,
        canvas: FlatCanvas,
        color: tuple[int, int, int, int],
        color_background: tuple[int, int, int, int],
    ) -> None:
        """Draw the ghost centered at (pos_x, pos_y) with directional eyes.

        Args:
            canvas: Target FlatCanvas pixel buffer.
            color: Primary RGBA color of the ghost body.
            color_background: Background RGBA color for bottom cutouts.
        """
        half = self.cels_size // 2
        radius = max(4, half - int(self.cels_size * 0.2))
        head_y = self.pos_y - (radius // 5)

        canvas.draw_circle(
            color=color,
            center_x=self.pos_x,
            center_y=head_y,
            radius=radius,
            long=1,
        )

        torso_h = (self.pos_y + radius) - head_y
        canvas.draw_rectangle(
            self.pos_x - radius,
            head_y,
            radius * 2,
            torso_h,
            color,
        )

        foot_w = max(1, (radius * 2) // 5)
        notch_h = max(2, radius // 3)
        bottom_y = self.pos_y + radius - notch_h
        canvas.draw_rectangle(
            self.pos_x - radius + foot_w,
            bottom_y,
            foot_w,
            notch_h,
            color_background,
        )
        canvas.draw_rectangle(
            self.pos_x + radius - (foot_w * 2),
            bottom_y,
            foot_w,
            notch_h,
            color_background,
        )

        eye_r = max(2, radius // 3)
        pupil_r = max(1, eye_r // 2)
        eye_sep = max(2, radius // 2)
        look_x = self.directions_l_r * max(1, pupil_r)
        look_y = self.directions_u_d * max(1, pupil_r)

        for side in (-1, 1):
            eye_x = self.pos_x + (side * eye_sep) + look_x
            eye_y = head_y + look_y
            canvas.draw_circle(
                color=(255, 255, 255, 255),
                center_x=eye_x,
                center_y=eye_y,
                radius=eye_r,
                long=1,
            )
            canvas.draw_circle(
                color=(20, 40, 180, 255),
                center_x=eye_x + (self.directions_l_r * max(1, pupil_r // 2)),
                center_y=eye_y + (self.directions_u_d * max(1, pupil_r // 2)),
                radius=pupil_r,
                long=1,
            )
