from collections import deque
from typing import Callable
from src.clases.visual.cell import Cell


class Rutes:
    """Provides shortest-path routing algorithms for ghosts.

    Attributes:
        grid: 2D matrix of Cell objects indexed as grid[y][x].
        rutes: Mapping of ghost colors to their pathfinding functions.
    """

    def __init__(self, grid: list[list[Cell]]) -> None:
        """Initialize the router with the active level maze grid.

        Args:
            grid: 2D list of Cell objects representing the maze.
        """
        self._grid = grid
        self._height = len(grid)
        self._width = len(grid[0]) if self._height > 0 else 0
        self.rutes: dict[str, RouteFunc] = {
            "red": self.bfs_path,
            "pink": self.bfs_path,
            "cyan": self.bfs_path,
            "orange": self.bfs_path,
        }

    def bfs_path(
        self,
        start: tuple[int, int],
        goal: tuple[int, int],
    ) -> list[Cell]:
        """Compute the shortest corridor path between two grid coordinates.

        Args:
            start: Starting (x, y) grid coordinates of the ghost.
            goal: Target (x, y) grid coordinates to reach.

        Returns:
            Ordered list of Cell objects from start to goal, or empty if
            no valid corridor path exists.
        """
        if not self._is_walkable(start) or not self._is_walkable(goal):
            return []
        if start == goal:
            return [self._grid[start[1]][start[0]]]

        queue: deque[tuple[int, int]] = deque([start])
        came_from: dict[tuple[int, int], tuple[int, int] | None] = {
            start: None
        }

        while queue:
            current = queue.popleft()
            if current == goal:
                return self._reconstruct_path(came_from, goal)

            for neighbor in self._get_walkable_neighbors(current):
                if neighbor not in came_from:
                    came_from[neighbor] = current
                    queue.append(neighbor)

        return []

    def _is_walkable(self, coords: tuple[int, int]) -> bool:
        """Check whether grid coordinates are inside bounds and not a wall.

        Args:
            coords: Tuple of (x, y) grid indices.

        Returns:
            True if the cell can be traversed, False otherwise.
        """
        x_pos, y_pos = coords
        if not (0 <= x_pos < self._width and 0 <= y_pos < self._height):
            return False
        return not self._grid[y_pos][x_pos].is_wall

    def _get_walkable_neighbors(
        self,
        coords: tuple[int, int],
    ) -> list[tuple[int, int]]:
        """Return adjacent orthogonal coordinates that are walkable corridors.

        Args:
            coords: Current (x, y) grid coordinates.

        Returns:
            List of valid neighboring (x, y) tuples.
        """
        x_pos, y_pos = coords
        candidates = [
            (x_pos, y_pos - 1),
            (x_pos, y_pos + 1),
            (x_pos - 1, y_pos),
            (x_pos + 1, y_pos),
        ]
        return [pos for pos in candidates if self._is_walkable(pos)]

    def _reconstruct_path(
        self,
        came_from: dict[tuple[int, int], tuple[int, int] | None],
        goal: tuple[int, int],
    ) -> list[Cell]:
        """Rebuild the ordered Cell list from the BFS parent map.

        Args:
            came_from: Map linking each visited coordinate to its predecessor.
            goal: Destination (x, y) coordinate.

        Returns:
            List of Cell instances from start to goal.
        """
        path: list[Cell] = []
        current: tuple[int, int] | None = goal

        while current is not None:
            cx, cy = current
            path.append(self._grid[cy][cx])
            current = came_from[current]

        path.reverse()
        return path