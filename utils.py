import pygame


def load_image(path, size, fallback_color):
    try:
        image = pygame.image.load(path).convert_alpha()
        image = pygame.transform.scale(image, size)
        return image
    except (FileNotFoundError, pygame.error):
        surface = pygame.Surface(size)
        surface.fill(fallback_color)
        return surface


class DummySound:
    def play(self):
        pass

    def set_volume(self, value):
        pass


def load_sound(path):
    try:
        return pygame.mixer.Sound(path)
    except (FileNotFoundError, pygame.error):
        return DummySound()


def load_font(path, size):
    try:
        return pygame.font.Font(path, size)
    except (FileNotFoundError, pygame.error):
        return pygame.font.SysFont("arial", size)