import pygame
from settings import *
from utils import load_image
from entities import Enemy
from items import Coin, Armor, Food


class Platform:
    def __init__(self, x, y, w, h, color=BROWN):
        self.rect = pygame.Rect(x, y, w, h)
        self.image = load_image("assets/platform.png", (w, h), color)

    def draw(self, surface):
        surface.blit(self.image, self.rect)


class Background:
    def __init__(self, level_index):
        self.level_index = level_index
        colors = {1: SKY_1, 2: SKY_2, 3: SKY_3}
        self.color = colors.get(level_index, SKY_1)
        self.image = load_image(f"assets/bg{level_index}.png", (WIDTH, HEIGHT), self.color)

    def draw(self, surface):
        surface.blit(self.image, (0, 0))
        overlay_color = {1: (80, 140, 210), 2: (180, 100, 70), 3: (25, 10, 45)}.get(self.level_index, (0, 0, 0))
        pygame.draw.rect(surface, overlay_color, (0, HEIGHT - 40, WIDTH, 40))


class Portal:
    def __init__(self, x, y):
        self.width = 50
        self.height = 80
        self.rect = pygame.Rect(x, y, self.width, self.height)
        self.active = False
        self.image_inactive = load_image("assets/portal_off.png", (self.width, self.height), PORTAL_INACTIVE)
        self.image_active = load_image("assets/portal_on.png", (self.width, self.height), PORTAL_ACTIVE)

    def update(self, kills_required, player):
        self.active = player.enemies_killed >= kills_required

    def check_enter(self, player, kills_required):
        if self.rect.colliderect(player.rect):
            if player.enemies_killed >= kills_required:
                return True
            else:
                if player.rect.centerx < self.rect.centerx:
                    player.rect.right = self.rect.left - 2
                else:
                    player.rect.left = self.rect.right + 2
        return False

    def draw(self, surface):
        image = self.image_active if self.active else self.image_inactive
        surface.blit(image, self.rect)


class Level:
    def __init__(self, index):
        self.index = index
        self.width = WIDTH
        self.background = Background(index)
        self.platforms = []
        self.enemies = []
        self.coins = []
        self.armor = None
        self.food = None
        self.portal = None
        self.player_start = (40, 495)
        self.build()

    def build(self):
        if self.index == 1:
            self.build_level_1()
        elif self.index == 2:
            self.build_level_2()
        else:
            self.build_level_3()

    def build_level_1(self):
        self.player_start = (40, 495)
        self.platforms = [
            Platform(0, 560, WIDTH, 40),
            Platform(150, 460, 140, 20),
            Platform(370, 400, 140, 20),
            Platform(580, 460, 140, 20),
            Platform(60, 320, 120, 20),
        ]
        self.enemies = [
            Enemy(260, 510, 200, 550),
            Enemy(420, 350, 380, 500),
            Enemy(620, 410, 590, 710),
            Enemy(500, 510, 450, 700),
        ]
        self.coins = [Coin(180, 440), Coin(400, 380), Coin(610, 440), Coin(90, 300), Coin(700, 540)]
        self.armor = Armor(90, 290)
        self.food = Food(400, 374)
        self.portal = Portal(730, 480)

    def build_level_2(self):
        self.player_start = (40, 495)
        self.platforms = [
            Platform(0, 560, WIDTH, 40),
            Platform(120, 480, 120, 20),
            Platform(280, 420, 120, 20),
            Platform(440, 480, 120, 20),
            Platform(600, 380, 150, 20),
            Platform(60, 260, 130, 20),
        ]
        self.enemies = [
            Enemy(150, 430, 120, 240),
            Enemy(310, 370, 280, 400),
            Enemy(470, 430, 440, 560),
            Enemy(630, 330, 600, 750),
            Enemy(90, 210, 60, 190),
            Enemy(400, 510, 350, 700),
        ]
        self.coins = [Coin(150, 460), Coin(310, 400), Coin(470, 460), Coin(640, 360), Coin(90, 240), Coin(400, 540)]
        self.armor = Armor(640, 350)
        self.food = Food(150, 454)
        self.portal = Portal(730, 480)

    def build_level_3(self):
        self.player_start = (40, 495)
        self.platforms = [
            Platform(0, 560, WIDTH, 40),
            Platform(100, 470, 100, 20),
            Platform(250, 400, 100, 20),
            Platform(400, 460, 100, 20),
            Platform(540, 340, 100, 20),
            Platform(650, 470, 100, 20),
            Platform(300, 240, 130, 20),
        ]
        self.enemies = [
            Enemy(130, 420, 100, 200),
            Enemy(280, 350, 250, 350),
            Enemy(430, 410, 400, 500),
            Enemy(570, 290, 540, 640),
            Enemy(680, 420, 650, 750),
            Enemy(330, 190, 300, 430),
            Enemy(500, 510, 450, 700),
        ]
        self.coins = [
            Coin(130, 450), Coin(280, 380), Coin(430, 440),
            Coin(570, 320), Coin(680, 450), Coin(340, 220),
        ]
        self.armor = Armor(570, 310)
        self.food = Food(340, 214)
        self.portal = Portal(730, 480)