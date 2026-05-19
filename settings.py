
class Settings:
    def __init__(self):
        """Initialize game static settings"""
        self.screen_width = 1520
        self.screen_height = 760
        self.bg_color = (0, 0, 250) # En hexadecimal #0000FA
        #Ship settings
        self.ship_limit = 3
        #Bullet settings
        self.bullet_height = 5
        self.bullet_width = 15
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 3
        #Alien settings
        self.fleet_drop_left_speed = 15
        self.fleet_direction = 1
        #How quickly the game speeds up
        self.speedup_scale = 2

        self.difficulty_level = "medium"
        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        """Initialize settings that change throughout the game"""
        if self.difficulty_level == "easy":
            self.ship_speed = 0.75
            self.bullet_speed = 1.5
            self.alien_speed = 0.5
            self.ship_limit = 4
            self.bullets_allowed = 8
        elif self.difficulty_level == "medium":
            self.ship_speed = 1.5
            self.bullet_speed = 3.0
            self.alien_speed = 1.0
            self.ship_limit = 3
            self.bullets_allowed = 4
        elif self.difficulty_level == "difficult":
            self.ship_speed = 2.0
            self.bullet_speed = 5.0
            self.alien_speed = 2.0
            self.ship_limit = 3
            self.bullets_allowed = 3

        #Fleet direction of 1 represents down; -1 represents up.
        self.fleet_direction = 1

    def increase_speed(self):
        """Increase speed settings"""
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale



