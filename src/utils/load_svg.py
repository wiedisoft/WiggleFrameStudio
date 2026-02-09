import io

import cairosvg
import pygame
from PIL import Image

from utils.logger import setup_logger

logger = setup_logger(__name__)


def load_svg(path, width_percent=None, surface=None):
    try:
        if width_percent is not None and surface is not None:
            screen_w = surface.get_width()
            target_width = int(screen_w * (width_percent / 100.0))

            png_bytes = cairosvg.svg2png(
                url=path,
                output_width=target_width
            )
        else:
            png_bytes = cairosvg.svg2png(url=path)

        image = Image.open(io.BytesIO(png_bytes)).convert("RGBA")
        return pygame.image.fromstring(image.tobytes(), image.size, image.mode)

    except Exception as e:
        logger.error(f"Error loading SVG '{path}': {e}")
        return pygame.Surface((200, 200), pygame.SRCALPHA)
