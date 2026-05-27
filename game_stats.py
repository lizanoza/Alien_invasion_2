import json
from pathlib import Path

class GameStats:
    """Track statistics for alien invasion"""
    def __init__(self, ai2_game):
        """Initialize statistics"""
        self.settings = ai2_game.settings
        self.reset_stats()

        #High score should never be reset
        self.high_score = self.get_saved_high_score()

    def get_saved_high_score(self):
        """Get high score from file, if it exists"""
        path = Path("high_score.json")
        try:
            contents = path.read_text()
            high_score = json.loads(contents)
            return high_score
        except FileNotFoundError:
            return 0

    def reset_stats(self):
        """Initialize statistics that can change during the game"""
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1
        self.settings.bullet_height = 5