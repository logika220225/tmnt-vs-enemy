import pygame
from settings import *
from utils import load_image


class Coin:
    def __init__(self, x, y):
        self.width = 20
        self.height = 20
        self.rect = pygame.Rect(x, y, self.width, self.height)
        self.collected = False
        self.value = COIN_VALUE
        self.image = load_image("assets/coin.png", (self.width, self.height), GOLD)

    def update(self, player):
        if not self.collected and self.rect.colliderect(player.rect):
            self.collected = True
            player.coins += self.value

    def draw(self, surface):
        if not self.collected:
            surface.blit(self.image, self.rect)


class Armor:
    def __init__(self, x, y):
        self.width = 30
        self.height = 30
        self.rect = pygame.Rect(x, y, self.width, self.height)
        self.collected = False
        self.reduction = ARMOR_REDUCTION
        self.image = load_image("assets/body.png", (self.width, self.height), SILVER)

    def update(self, player):
        if not self.collected and self.rect.colliderect(player.rect):
            self.collected = True
            player.damage_reduction = min(0.75, player.damage_reduction + self.reduction)

    def draw(self, surface):
        if not self.collected:
            surface.blit(self.image, self.rect)


class Food:
    def __init__(self, x, y):
        self.width = 26
        self.height = 26
        self.rect = pygame.Rect(x, y, self.width, self.height)
        self.collected = False
        self.heal_amount = FOOD_HEAL
        self.image = load_image("assets/pizza.png", (self.width, self.height), GREEN)

    def update(self, player):
        if not self.collected and self.rect.colliderect(player.rect):
            self.collected = True
            player.heal(self.heal_amount)

    def draw(self, surface):
        if not self.collected:
            surface.blit(self.image, self.rect)


class Arrow:
    def __init__(self, x, y, direction):
        self.width = 20
        self.height = 6
        self.rect = pygame.Rect(x, y, self.width, self.height)
        self.direction = direction
        self.speed = ARROW_SPEED
        self.damage = BOW_DAMAGE
        self.active = True
        self.image = load_image("assets/arrow.png", (self.width, self.height), YELLOW)

    def update(self, level_width, platforms):
        if not self.active:
            return
        self.rect.x += self.speed * self.direction
        if self.rect.right < 0 or self.rect.left > level_width:
            self.active = False
        for plat in platforms:
            if self.rect.colliderect(plat.rect):
                self.active = False

    def check_hit(self, enemies):
        if not self.active:
            return None
        for enemy in enemies:
            if enemy.alive and self.rect.colliderect(enemy.rect):
                killed = enemy.take_damage(self.damage)
                self.active = False
                return killed
        return None

    def draw(self, surface):
        if self.active:
            surface.blit(self.image, self.rect)


class Sword:
    def __init__(self):
        self.damage = SWORD_DAMAGE
        self.range = SWORD_RANGE
        self.cooldown = SWORD_COOLDOWN
        self.timer = 0

    def update(self, dt):
        if self.timer > 0:
            self.timer -= dt

    def can_attack(self):
        return self.timer <= 0

    def attack(self, player, enemies):
        if not self.can_attack():
            return 0
        self.timer = self.cooldown
        if player.facing == 1:
            hitbox = pygame.Rect(player.rect.right, player.rect.y, self.range, player.rect.height)
        else:
            hitbox = pygame.Rect(player.rect.left - self.range, player.rect.y, self.range, player.rect.height)
        kills = 0
        for enemy in enemies:
            if enemy.alive and hitbox.colliderect(enemy.rect):
                if enemy.take_damage(self.damage):
                    kills += 1
        return kills


class Bow:
    def __init__(self):
        self.cooldown = ARROW_COOLDOWN
        self.timer = 0

    def update(self, dt):
        if self.timer > 0:
            self.timer -= dt

    def can_attack(self):
        return self.timer <= 0

    def shoot(self, player):
        if not self.can_attack():
            return None
        self.timer = self.cooldown
        offset = player.rect.width if player.facing == 1 else -20
        arrow = Arrow(player.rect.x + offset, player.rect.centery - 3, player.facing)
        return arrow