class Settings:

    def __init__(self):
        # Screen
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (135, 206, 235)

        # Ship
        self.ship_speed = 1.5
        self.ship_limit = 3

        # Bullets
        self.bullet_speed = 2.8
        self.bullet_width = 3.7
        self.bullet_height = 15
        self.bullet_color = (255, 0, 255)
        self.bullets_allowed = 10

        # Blasters
        self.blaster_speed = 3.0     # faster for visual effect
        self.blaster_width = 120     # not used when using image
        self.blaster_height = 40
        self.blaster_color = (255, 0, 0)
        self.blasters_allowed = 1
        self.blaster_image = "images/blaster.png"   

        # Aliens
        self.alien_speed = 1.0

        # Fleet
        self.fleet_drop_speed = 10
        self.fleet_direction = 1

        # Scaling
        self.speedup_scale = 1.2
        self.score_scale = 1.5

        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        self.ship_speed = 1.5
        self.bullet_speed = 2.5
        self.alien_speed = 1.0

        self.fleet_direction = 1
        self.alien_points = 50

    def increase_speed(self):
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.alien_speed *= self.speedup_scale
        self.alien_points = int(self.alien_points * self.score_scale)
        print(self.alien_points)
