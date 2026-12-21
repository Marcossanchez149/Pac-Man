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
        if self.type == "circle" and other.type == "circle":
            return Hitbox.verif_touch_circlses(self, other)
        elif self.type == "circle" and other.type == "rectngle":
            return Hitbox.verif_touch_rectangle_circle(self, other)
        elif self.type == "rectngle" and other.type == "circle":
            return Hitbox.verif_touch_rectangle_circle(other, self)
        else:
            return Hitbox.verif_touch_rectangles(self, other)

    @staticmethod
    def verif_touch_circlses(first: "Hitbox", second: "Hitbox") -> bool:
        pos_x = (second.x - first.x) ** 2
        pos_y = (second.y - first.y) ** 2
        radiar = (second.whidt + first.whidt) ** 2
        return (pos_x + pos_y) <= radiar

    @staticmethod
    def verif_touch_rectangle_circle(
       circle: "Hitbox",
       rectangle: "Hitbox"
       ) -> bool:
        pos_x = max(rectangle.x, min(rectangle.whidt + rectangle.x, circle.x))
        pos_y = max(rectangle.y, min(rectangle.height + rectangle.y, circle.y))
        pos_x = (circle.x - pos_x) ** 2
        pos_y = (circle.y - pos_y) ** 2
        return pos_x + pos_y <= circle.whidt ** 2

    @staticmethod
    def verif_touch_rectangles(first: "Hitbox", second: "Hitbox") -> bool:
        return (
            first.x <= second.x + second.whidt
            and second.x <= first.x + first.whidt
            and first.y <= second.y + second.height
            and second.y <= first.y + first.height
        )
