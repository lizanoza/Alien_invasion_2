import sys
import pygame
from time import sleep
from pathlib import Path
import json

from settings import Settings
from game_stats import GameStats
from scoreboard import Scoreboard
from button import Button
from ship import Ship
from bullet import Bullet
from alien import Alien

class AlienInvasion2:
    def __init__(self):
        pygame.init()
        pygame.mixer.init() #Inicializa el sistema de audio
        self.clock = pygame.time.Clock()
        self.settings = Settings()
        self.screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
        pygame.mixer.music.load("sounds/musica_fondo2.mp3")
        pygame.mixer.music.set_volume(0.3)
        self.menu_music = "sounds/musica_fondo1.mp3"
        self.game_music = "sounds/musica_fondo2.mp3"
        self.button_click_sound = pygame.mixer.Sound("sounds/button_click_sound.mp3")
        self.play_button_sound = pygame.mixer.Sound("sounds/play_button_sound.mp3")
        self.bullet_sound = pygame.mixer.Sound("sounds/laser2.mp3")
        self.bullet_sound.set_volume(0.6)
        self.explosion_sound = pygame.mixer.Sound("sounds/explosion_sound.mp3")
        self.explosion_sound.set_volume(0.3)
        self.settings.screen_widht = self.screen.get_rect().width
        self.settings.screen_height = self.screen.get_rect().height
        pygame.display.set_caption("Alien Invasion 2")
        self.stats = GameStats(self)
        self.sb = Scoreboard(self)
        self.ship2 = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
        self._create_fleet()
        self.play_button = Button(self, "Play")
        self._make_difficulty_buttons()
        self._play_menu_music()
        self.game_active = False

    def _make_difficulty_buttons(self):
        self.easy_button = Button(self, "Easy")
        self.medium_button = Button(self, "Medium")
        self.difficult_button = Button(self, "Difficult")

        #Position buttons so they dont overlap
        self.easy_button.rect.top = (self.play_button.rect.top + 1.5 * self.play_button.rect.height)
        self.easy_button._update_msg_position()

        self.medium_button.rect.top = (self.easy_button.rect.top + 1.5 * self.easy_button.rect.height)
        self.medium_button._update_msg_position()

        self.difficult_button.rect.top = (self.medium_button.rect.top + 1.5 * self.medium_button.rect.height)
        self.difficult_button._update_msg_position()

    def run_game(self):
        while True:
            self._check_events()

            if self.game_active:
                self.ship2.update()
                self._update_bullets()
                self._update_aliens()

            self._update_screen()
            self.clock.tick(60)

    def _check_events(self):
        """Respond to keypresses and mouse events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._close_game()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                self._check_play_button(mouse_pos)
                self._check_difficulty_buttons(mouse_pos)

    def _check_play_button(self, mouse_pos):
        """Start a new game when the player click play"""
        button_clicked = self.play_button.rect.collidepoint(mouse_pos)
        if button_clicked and not self.game_active:
            #Make sound
            self.play_button_sound.play()
            #Reset settings
            self.settings.initialize_dynamic_settings()
            #Start a new game
            self._start_game()
            #Reset the game statistics
            self.stats.reset_stats()
            self.sb.prep_score()
            self.sb.prep_level()
            self.sb.prep_ships()

    def _check_difficulty_buttons(self, mouse_pos):
        """Set the appropriate difficulty level."""
        easy_button_clicked = self.easy_button.rect.collidepoint(mouse_pos)
        medium_button_clicked = self.medium_button.rect.collidepoint(mouse_pos)
        difficult_button_clicked = self.difficult_button.rect.collidepoint(mouse_pos)

        if easy_button_clicked:
            self.settings.difficulty_level = "easy"
            self.easy_button.set_highlighted_color()
            self.medium_button.set_base_color()
            self.difficult_button.set_base_color()
            self.button_click_sound.play()
        elif medium_button_clicked:
            self.settings.difficulty_level = "medium"
            self.medium_button.set_highlighted_color()
            self.easy_button.set_base_color()
            self.difficult_button.set_base_color()
            self.button_click_sound.play()
        elif difficult_button_clicked:
            self.settings. difficulty_level = "difficult"
            self.difficult_button.set_highlighted_color()
            self.easy_button.set_base_color()
            self.medium_button.set_base_color()
            self.button_click_sound.play()

    def _check_keydown_events(self, event):
        if event.key == pygame.K_RIGHT:
            self.ship2.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship2.moving_left = True
        elif event.key == pygame.K_UP:
            self.ship2.moving_up = True
        elif event.key == pygame.K_DOWN:
            self.ship2.moving_down = True
        elif event.key == pygame.K_q:
            self._close_game()
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()
        elif event.key == pygame.K_p:
            if not self.game_active:
                self._start_game()

    def _check_keyup_events(self, event):
        if event.key == pygame.K_RIGHT:
            self.ship2.moving_right = False
        if event.key == pygame.K_LEFT:
            self.ship2.moving_left = False
        elif event.key == pygame.K_UP:
            self.ship2.moving_up = False
        elif event.key == pygame.K_DOWN:
            self.ship2.moving_down = False

    def _start_game(self):
        """Reset game statistics and start the game"""
        # Reset game statistics
        self.stats.reset_stats()
        self.game_active = True

        # Get rid of any remaining aliens and bullets
        self.aliens.empty()
        self.bullets.empty()

        # Create a new fleet and center the ship
        self._create_fleet()
        self.ship2.center_ship()

        # Play background music
        self._play_game_music()

        # Hide the mouse cursor
        pygame.mouse.set_visible(False)

    def _fire_bullet(self):
        """Create a new bullet and add it to the bullet group"""
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)

            #Laser sound
            self.bullet_sound.play()

    def _update_bullets(self):
        """Update position of bullets and get rid of old bullets"""
        self.bullets.update()
        # Get rid of bullets that have disappeared
        for bullet in self.bullets.copy():
            if bullet.rect.left >= self.settings.screen_width:
                bullet.kill()  # alternativa a self.bullets.remove(bullet)

        self._check_bullets_aliens_collisions()

    def _check_bullets_aliens_collisions(self):
        """Respond to bullet-alien collisions"""
        # Remove any aliens and bullets that have collided.
        collisions = pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)

        if collisions:
            for aliens in collisions.values():
                self.stats.score += self.settings.alien_points * len(aliens)
            self.sb.prep_score()
            self.sb.check_high_score()
            self.explosion_sound.play()

        if not self.aliens:
            # Destroy existing bullets and create a new fleet.
            self.bullets.empty()
            self._create_fleet()
            self.settings.increase_speed()
            # Increase level
            self.stats.level += 1
            self.sb.prep_level()

    def _create_fleet(self):
        """Create the fleet of aliens"""
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size
        current_x, current_y = (6 * alien_width), (2 * alien_height)

        while current_y < (self.settings.screen_height - 2 * alien_height):
            while current_x < (self.settings.screen_width - 4 * alien_width):
                self._create_alien(current_x, current_y)
                current_x += 2 * alien_width

            #Finished a row, reset x value, and increment y value
            current_x = 6 * alien_width
            current_y += 2 * alien_height

    def _create_alien(self, x_position, y_position):
        """Create an alien and place it in the row"""
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.y = y_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)

    def _update_aliens(self):
        """Check if the fleet is at an edge, then update positions"""
        self._check_fleet_edges()
        self.aliens.update()

        #Look for alien ship collisions
        if pygame.sprite.spritecollideany(self.ship2, self.aliens):
            self._ship_hit()

        self._check_aliens_bottom()

    def _check_fleet_edges(self):
        """Respond appropriately if any aliens have reach an edge"""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        """Move the entire fleet to the left and change the fleets direction"""
        for alien in self.aliens.sprites():
            alien.rect.x -= self.settings.fleet_drop_left_speed
        self.settings.fleet_direction *= -1

    def _check_aliens_bottom(self):
        """Check if any aliens have reached the left bottom of the screen"""
        for alien in self.aliens.sprites():
            if alien.rect.left <= 0:
                #Treat the same as if the ship got hit
                self._ship_hit()
                break

    def _ship_hit(self):
        """Respond to the ship being hit by an alien"""
        if self.stats.ships_left > 0:
            #Decrement ships_left
            self.stats.ships_left -= 1
            self.sb.prep_ships() #Dibuja las naves que quedan

            # Make explosion sound when ship is hit
            self.explosion_sound.play()

            #Get rid of any remaining bullets and aliens
            self.bullets.empty()
            self.aliens.empty()

            #Create a new fleet and center the ship
            self._create_fleet()
            self.ship2.center_ship()

            #Pause
            sleep(1)
        else:
            self.game_active = False
            self._play_menu_music()
            pygame.mouse.set_visible(True)

    def _update_screen(self):
        self.screen.fill(self.settings.bg_color)
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.ship2.blitme2()
        self.aliens.draw(self.screen)
        self.sb.show_score()

        #Draw the play button if the game is inactive
        if not self.game_active:
            self.play_button.draw_button()
            self.easy_button.draw_button()
            self.medium_button.draw_button()
            self.difficult_button.draw_button()

        pygame.display.flip()

    def _play_menu_music(self):
        pygame.mixer.music.load(self.menu_music)
        pygame.mixer.music.set_volume(0.3)
        pygame.mixer.music.play(-1)

    def _play_game_music(self):
        pygame.mixer.music.load(self.game_music)
        pygame.mixer.music.set_volume(0.3)
        pygame.mixer.music.play(-1)

    def _close_game(self):
        """Save high score and exit"""
        saved_high_score = self.stats.get_saved_high_score()
        if self.stats.high_score > saved_high_score:
            path = Path("high_score.json")
            contents = json.dumps(self.stats.high_score)
            path.write_text(contents)

        sys.exit()


if __name__=='__main__':
    ai2 = AlienInvasion2()
    ai2.run_game()