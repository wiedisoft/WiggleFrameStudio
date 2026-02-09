import os

import pygame

from utils.logger import setup_logger

logger = setup_logger(__name__)
pygame.init()

# Fonts
FONT = "assets/Chewy-Regular.ttf"
ICONS = "assets/Font Awesome 7 Free-Solid-900.otf"
if not os.path.exists(FONT):
    logger.error(f"font file not found: {FONT}")
    raise FileNotFoundError(f"font file not found: {FONT}")

FONT_LOGO = 15
FONT_SUB_TITLE = 10
FONT_REGULAR = 7
FONT_DIALOG = 4
FONT_SMALL = 2
FONT_TINY = 1

COLOR_TITLE = (255, 255, 255)
COLOR_SUB_TITLE = (200, 200, 200)
COLOR_HIGHLIGHT = (253, 91, 78)
COLOR_ACCENT = (254, 202, 56)
COLOR_FOREGROUND = (0, 174, 199)
COLOR_FOREGROUND_DARK = (9, 36, 66)

BACKGROUND_COLOR = (1, 5, 32)
