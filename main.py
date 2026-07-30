import pygame
import sys
from settings import *
from entities import Player
from items import Sword, Bow
from world import Level
from ui import HUD, GameOverScreen, VictoryScreen, StartScreen

pygame.mixer.init()
pygame.mixer.music.load('assets/bg tmnt.mp3')
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.2)

class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.hud = HUD()
        self.game_over_screen = GameOverScreen()
        self.victory_screen = VictoryScreen()
        self.start_screen = StartScreen()
        self.state = "START"
        self.arrows = []
        self.level_index = 1
        self.level = None
        self.player = None
        self.sword = None
        self.bow = None

    def new_game(self):
        self.player = None
        self.level_index = 1
        self.load_level(self.level_index)
        self.state = "PLAYING"

    def load_level(self, index):
        self.level = Level(index)
        start_x, start_y = self.level.player_start
        if self.player is None:
            self.player = Player(start_x, start_y)
        else:
            saved_hp = self.player.hp
            saved_coins = self.player.coins
            saved_weapon = self.player.weapon
            saved_reduction = self.player.damage_reduction
            self.player = Player(start_x, start_y)
            self.player.hp = saved_hp
            self.player.coins = saved_coins
            self.player.weapon = saved_weapon
            self.player.damage_reduction = saved_reduction
        self.sword = Sword()
        self.bow = Bow()
        self.arrows = []

    def handle_attack(self):
        if self.player.weapon == "sword":
            kills = self.sword.attack(self.player, self.level.enemies)
            self.player.enemies_killed += kills
        else:
            arrow = self.bow.shoot(self.player)
            if arrow:
                self.arrows.append(arrow)

    def update_playing(self, dt, keys):
        self.player.handle_input(keys)
        self.player.update(self.level.platforms, self.level.width, dt)

        for enemy in self.level.enemies:
            enemy.update(dt)
            enemy.try_damage_player(self.player)

        for coin in self.level.coins:
            coin.update(self.player)
        if self.level.armor:
            self.level.armor.update(self.player)
        if self.level.food:
            self.level.food.update(self.player)

        self.sword.update(dt)
        self.bow.update(dt)

        for arrow in self.arrows:
            arrow.update(self.level.width, self.level.platforms)
            killed = arrow.check_hit(self.level.enemies)
            if killed:
                self.player.enemies_killed += 1
        self.arrows = [a for a in self.arrows if a.active]

        self.level.portal.update(KILLS_REQUIRED, self.player)
        if self.level.portal.check_enter(self.player, KILLS_REQUIRED):
            self.advance_level()

        if self.player.hp <= 0:
            self.state = "GAME_OVER"

    def advance_level(self):
        if self.level_index >= 3:
            self.state = "VICTORY"
        else:
            self.level_index += 1
            self.load_level(self.level_index)

    def draw_playing(self):
        self.level.background.draw(self.screen)
        for plat in self.level.platforms:
            plat.draw(self.screen)
        for coin in self.level.coins:
            coin.draw(self.screen)
        if self.level.armor:
            self.level.armor.draw(self.screen)
        if self.level.food:
            self.level.food.draw(self.screen)
        for enemy in self.level.enemies:
            enemy.draw(self.screen)
        for arrow in self.arrows:
            arrow.draw(self.screen)
        self.level.portal.draw(self.screen)
        self.player.draw(self.screen)
        self.hud.draw(self.screen, self.player, self.level_index, KILLS_REQUIRED)

    def run(self):
        running = True
        while running:
            dt = self.clock.tick(FPS)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.KEYDOWN:
                    if self.state == "START" and event.key == pygame.K_RETURN:
                        self.new_game()
                    elif self.state == "PLAYING":
                        if event.key == pygame.K_f:
                            self.handle_attack()
                        if event.key == pygame.K_q:
                            self.player.weapon = "bow" if self.player.weapon == "sword" else "sword"
                    elif self.state in ("GAME_OVER", "VICTORY") and event.key == pygame.K_r:
                        self.new_game()

            keys = pygame.key.get_pressed()

            if self.state == "START":
                self.start_screen.draw(self.screen)
            elif self.state == "PLAYING":
                self.update_playing(dt, keys)
                self.draw_playing()
            elif self.state == "GAME_OVER":
                self.game_over_screen.draw(self.screen)
            elif self.state == "VICTORY":
                self.victory_screen.draw(self.screen, self.player.coins if self.player else 0)

            pygame.display.flip()

        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = Game()
    game.run()