import sys

import pygame

from time import sleep

from settings import Settings
from ship import Ship
from bullet import Bullet
from alien import Alien
from game_stats import GameStats
from button import Button
from scoreboard import Scoreboard

from blaster import Blaster


class AlienInvasion:

    def __init__(self):
        pygame.init()

        pygame.display.set_caption("Alien Invasion")
        self.clock = pygame.time.Clock()
        self.settings = Settings()

        self.screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
        self.settings.screen_width = self.screen.get_rect().width
        self.settings.screen_height = self.screen.get_rect().height

        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()

        self.blasters = pygame.sprite.Group()

        self.stats = GameStats(self)
        self.sb = Scoreboard(self)

        self._create_fleet()

        self.bg_image = pygame.image.load("images/cloud.png").convert_alpha()
        self.bg_rect = self.bg_image.get_rect()
        self.bg_rect.center = (self.settings.screen_width // 2, self.settings.screen_height // 2)

 
        self.game_active = False
        self.play_button = Button(self, "play")


    def run_game(self):

        while True:
            self._check_events()

            if self.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()
                self._update_blasters()

            
            self.clock.tick(60)
            self._update_screen() 
            self.bullets.update()
            self.blasters.update()

            

    def _update_aliens(self):
        self._check_fleet_edges()
        self.aliens.update()

        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            print("shit, ship hit!!!!")
            self._ship_hit()

        self._check_aliens_bottom()    

    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)       
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self._check_play_button(mouse_pos)    

    def _check_play_button (self, mouse_pos):
        button_clicked = self.play_button.rect.collidepoint(mouse_pos)
        if button_clicked and not self.game_active:
            self.stats.reset_stats()
            self.sb.prep_score()                    
            self.sb.prep_level()
            self.sb.prep_ships()
            self.game_active = True                    

            self.bullets.empty()
            self.aliens.empty()

            self._create_fleet()
            self.ship.center_ship()

            self.settings.initialize_dynamic_settings() 

            pygame.mouse.set_visible(False)

    def _check_keyup_events (self,event):
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False  

    def _check_keydown_events (self, event):
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True  
        elif event.key == pygame.K_q:
            sys.exit()
        elif event.key == pygame.K_SPACE:        
            self._fire_bullet()
        elif event.key == pygame.K_x:
            self._fire_blaster()    

    def _fire_bullet (self):
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)

    def _fire_blaster (self):
        if len(self.blasters) < self.settings.blasters_allowed:
            new_blaster = Blaster(self)
            self.blasters.add(new_blaster)

    def _update_screen(self): 
        self.screen.fill(self.settings.bg_color)        # first paint solid color
        self.screen.blit(self.bg_image, self.bg_rect)   # centered background PNG

        self.ship.blime()
        self.aliens.draw(self.screen)

        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        
        for blaster in self.blasters.sprites():
            blaster.draw_blaster()

        self.sb.show_score()

        if not self.game_active:
            self.play_button.draw_button()
    
        pygame.display.flip()

        
    def _check_bullets_alien_colisions(self):
         colisions = pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)        
         if colisions:
             for alien in colisions.values():
                self.stats.score += self.settings.alien_points
             self.sb.prep_score()
             self.sb.check_high_score()
        
         if not self.aliens:
            self.bullets.empty()
            self._create_fleet()
            self.settings.increase_speed()

            self.stats.level += 1
            self.sb.prep_level()


    def _check_blasters_alien_collisions(self):
    # Detect collisions but keep blasters alive
        collisions = pygame.sprite.groupcollide(
            self.blasters, self.aliens, False, True  # keep blaster, destroy alien
         )

        if collisions:
            for alien_group in collisions.values():
                self.stats.score += self.settings.alien_points * len(alien_group)
            self.sb.prep_score()
            self.sb.check_high_score()

    # If all aliens destroyed → new level
        if not self.aliens:
            self.blasters.empty()
            self._create_fleet()
            self.settings.increase_speed()
            self.stats.level += 1
            self.sb.prep_level()
  

    def _update_blasters(self):
        self.blasters.update()

    # remove off-screen blasters
        for blaster in self.blasters.copy():
            if blaster.rect.bottom <= 0:
                self.blasters.remove(blaster)

    # check collisions (destroy alien, keep blaster)
        self._check_blasters_alien_collisions()


    def _update_bullets(self):
        self.bullets.update()

        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)

        self._check_bullets_alien_colisions()

    def _create_fleet(self):
        alien = Alien(self)

        alien_width,alien_height = alien.rect.size

        curent_x, current_y = alien_width, alien_height

        while current_y < (self.settings.screen_height - 3 * alien_height):
            while curent_x < (self.settings.screen_width - 2* alien_width):
                self._create_alien(curent_x, current_y)    
                curent_x += 2 * alien_width

            curent_x = alien_width
            current_y += 2 * alien_height    


    def _create_alien(self, x_postion, y_position):
        new_alien = Alien(self)
        new_alien.x = x_postion
        new_alien.rect.x = x_postion
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)

    def _check_fleet_edges(self):
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1                


    def _ship_hit (self):
        if self.stats.ships_left > 0:       
            self.stats.ships_left -= 1
            self.sb.prep_ships()

            self.bullets.empty()
            self.aliens.empty()
            self._create_fleet()

            sleep(0.5)
        else: 
            self.game_active = False
            pygame.mouse.set_visible(True)

    def _check_aliens_bottom (self):
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                self._ship_hit()
                break


if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()


