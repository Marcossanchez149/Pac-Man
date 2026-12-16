class Hitbox:
    def __init__(
            self,
            x: int,
            y: int,
            whidt: int,
            height: int = 0,
            tipe: str = "rectngle"):
        self.x = x
        self.y = y
        self.whidt = whidt
        self.height = height
        self.type = tipe

    def verif_touch(self, other: "Hitbox") -> bool:
        pass
