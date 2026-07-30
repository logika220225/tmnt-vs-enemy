import pygame
from settings import *
from utils import load_image


class Player:
    def __init__(self, x, y):
        self.width = PLAYER_WIDTH
        self.height = PLAYER_HEIGHT
        self.rect = pygame.Rect(x, y, self.width, self.height)
        self.vel_x = 0
        self.vel_y = 0
        self.on_ground = False
        self.facing = 1
        self.hp = PLAYER_START_HP
        self.max_hp = PLAYER_MAX_HP
        self.coins = 0
        self.enemies_killed = 0
        self.weapon = "sword"
        self.damage_reduction = 0.0
        self.invincible_timer = 0
        self.image = load_image("assets/leonardo.png", (self.width, self.height), BLUE)

    def handle_input(self, keys):
        self.vel_x = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vel_x = -PLAYER_SPEED
            self.facing = -1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vel_x = PLAYER_SPEED
            self.facing = 1
        if (keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]) and self.on_ground:
            self.vel_y = JUMP_STRENGTH
            self.on_ground = False

    def apply_gravity(self):
        self.vel_y += GRAVITY
        if self.vel_y > MAX_FALL_SPEED:
            self.vel_y = MAX_FALL_SPEED

    def move_and_collide(self, platforms):
        self.rect.x += self.vel_x
        for plat in platforms:
            if self.rect.colliderect(plat.rect):
                if self.vel_x > 0:
                    self.rect.right = plat.rect.left
                elif self.vel_x < 0:
                    self.rect.left = plat.rect.right

        self.rect.y += self.vel_y
        self.on_ground = False
        for plat in platforms:
            if self.rect.colliderect(plat.rect):
                if self.vel_y > 0:
                    self.rect.bottom = plat.rect.top
                    self.on_ground = True
                    self.vel_y = 0
                elif self.vel_y < 0:
                    self.rect.top = plat.rect.bottom
                    self.vel_y = 0

    def clamp_bounds(self, level_width):
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > level_width:
            self.rect.right = level_width
        if self.rect.top > HEIGHT:
            self.take_damage(self.hp)

    def take_damage(self, amount):
        if self.invincible_timer > 0:
            return
        reduced = amount * (1 - self.damage_reduction)
        self.hp -= reduced
        if self.hp < 0:
            self.hp = 0
        self.invincible_timer = 600

    def heal(self, amount):
        self.hp += amount
        if self.hp > self.max_hp:
            self.hp = self.max_hp

    def update(self, platforms, level_width, dt):
        self.apply_gravity()
        self.move_and_collide(platforms)
        self.clamp_bounds(level_width)
        if self.invincible_timer > 0:
            self.invincible_timer -= dt

    def draw(self, surface):
        if self.invincible_timer > 0 and (self.invincible_timer // 100) % 2 == 0:
            return
        surface.blit(self.image, self.rect)


class Enemy:
    def __init__(self, x, y, patrol_left, patrol_right):
        self.width = ENEMY_WIDTH
        self.height = ENEMY_HEIGHT
        self.rect = pygame.Rect(x, y, self.width, self.height)
        self.patrol_left = patrol_left
        self.patrol_right = patrol_right
        self.direction = 1
        self.speed = ENEMY_SPEED
        self.hp = ENEMY_MAX_HP
        self.max_hp = ENEMY_MAX_HP
        self.alive = True
        self.damage = ENEMY_DAMAGE
        self.hit_cooldown = 0
        self.image = load_image("assets/shredder.png", (self.width, self.height), RED)

    def update(self, dt):
        if not self.alive:
            return
        self.rect.x += self.speed * self.direction
        if self.rect.left <= self.patrol_left:
            self.rect.left = self.patrol_left
            self.direction = 1
        if self.rect.right >= self.patrol_right:
            self.rect.right = self.patrol_right
            self.direction = -1
        if self.hit_cooldown > 0:
            self.hit_cooldown -= dt

    def take_damage(self, amount):
        if not self.alive:
            return False
        self.hp -= amount
        if self.hp <= 0:
            self.alive = False
            return True
        return False

    def try_damage_player(self, player):
        if not self.alive:
            return
        if self.hit_cooldown <= 0 and self.rect.colliderect(player.rect):
            player.take_damage(self.damage)
            self.hit_cooldown = 700

    def draw(self, surface):
        if not self.alive:
            return
        surface.blit(self.image, self.rect)
        bar_width = self.width
        bar_height = 5
        ratio = max(self.hp, 0) / self.max_hp
        pygame.draw.rect(surface, DARK_GRAY, (self.rect.x, self.rect.y - 10, bar_width, bar_height))
        pygame.draw.rect(surface, GREEN, (self.rect.x, self.rect.y - 10, int(bar_width * ratio), bar_height))