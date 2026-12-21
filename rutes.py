from clases.visual.cells import Cell


class Rutes():
    def __init__(self):
        self.rutes = {
            "red": self._red_rute,
            "pink": self._pink_rute,
            "blue": self._blue_rute,
            "orange": self._orange_rute
        }

    def _red_rute(
            self,
            start: tuple[int, int],
            end: tuple[int, int],
            not_pased: Cell = None
            ) -> list[Cell]:
        pass

    def _pink_rute(
            self,
            start: tuple[int, int],
            end: tuple[int, int],
            not_pased: Cell = None
            ) -> list[Cell]:
        pass

    def _blue_rute(
            self,
            start: tuple[int, int],
            end: tuple[int, int],
            not_pased: Cell = None
            ) -> list[Cell]:
        pass

    def _orange_rute(
            self,
            start: tuple[int, int],
            end: tuple[int, int],
            not_pased: Cell = None
            ) -> list[Cell]:
        pass
