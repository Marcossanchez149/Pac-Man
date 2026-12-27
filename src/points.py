
class GameState:
    def __init__(self, score: int, lives: int = 3):
        self.score = score
        self.lives = lives


score = GameState(0)
