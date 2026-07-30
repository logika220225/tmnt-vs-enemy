import pygame
from settings import *
from utils import load_font


class HUD:
    def __init__(self):
        self.font = load_font(None, 24)
        self.big_font = load_font(None, 36)

    def draw(self, surface, player, level_index, kills_required):
        pygame.draw.rect(surface, DARK_GRAY, (10, 10, 210, 30))
        ratio = max(player.hp, 0) / player.max_hp
        pygame.draw.rect(surface, RED, (10, 10, int(210 * ratio), 30))
        hp_text = self.font.render(f"HP: {int(player.hp)}/{player.max_hp}", True, WHITE)
        surface.blit(hp_text, (16, 15))

        coin_text = self.font.render(f"Coins: {player.coins}", True, GOLD)
        surface.blit(coin_text, (10, 50))

        kills_text = self.font.render(f"Kills: {player.enemies_killed}/{kills_required}", True, WHITE)
        surface.blit(kills_text, (10, 75))

        weapon_text = self.font.render(f"Weapon: {player.weapon.upper()} (Q to switch)", True, WHITE)
        surface.blit(weapon_text, (10, 100))

        level_text = self.font.render(f"Level {level_index}/3", True, WHITE)
        surface.blit(level_text, (WIDTH - 120, 15))

        if player.enemies_killed >= kills_required:
            portal_text = self.font.render("Portal Active! Find the exit.", True, GREEN)
            surface.blit(portal_text, (WIDTH // 2 - 110, 15))


def draw_center_text(surface, text, font, color, y_offset=0):
    rendered = font.render(text, True, color)
    rect = rendered.get_rect(center=(WIDTH // 2, HEIGHT // 2 + y_offset))
    surface.blit(rendered, rect)


class GameOverScreen:
    def __init__(self):
        self.font = load_font(None, 64)
        self.small_font = load_font(None, 28)

    def draw(self, surface):
        surface.fill(BLACK)
        draw_center_text(surface, "GAME OVER", self.font, RED, -40)
        draw_center_text(surface, "Press R to Restart", self.small_font, WHITE, 30)


class VictoryScreen:
    def __init__(self):
        self.font = load_font(None, 64)
        self.small_font = load_font(None, 28)

    def draw(self, surface, coins):
        surface.fill((10, 30, 10))
        draw_center_text(surface, "VICTORY!", self.font, GOLD, -60)
        draw_center_text(surface, "You have conquered all 3 realms.", self.small_font, WHITE, 0)
        draw_center_text(surface, f"Total Coins Collected: {coins}", self.small_font, GOLD, 35)
        draw_center_text(surface, "Press R to Play Again", self.small_font, WHITE, 75)


class StartScreen:
    def __init__(self):
        self.font = load_font(None, 56)
        self.small_font = load_font(None, 24)

    def draw(self, surface):
        surface.fill((15, 15, 40))
        draw_center_text(surface, "REALM OF TRIALS", self.font, GOLD, -80)
        draw_center_text(surface, "Arrows/WASD to move, SPACE to jump", self.small_font, WHITE, -10)
        draw_center_text(surface, "F to attack, Q to switch weapon", self.small_font, WHITE, 20)
        draw_center_text(surface, "Kill 3 enemies then reach the Portal", self.small_font, WHITE, 50)
        draw_center_text(surface, "Press ENTER to Start", self.small_font, GREEN, 90)