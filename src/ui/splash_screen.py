import pygame

import resources.styles as styles
from ui.components.image_component import ImageComponent
from ui.components.text_box import TextBox
from utils.load_svg import load_svg
from utils.logger import setup_logger

logger = setup_logger(__name__)


class SplashScreen:
    def __init__(self, screen):
        self.screen = screen
        self.logo_surface = load_svg("assets/logo.svg", width_percent=30,
                                     surface=self.screen)

        self.logo = ImageComponent(
            self.logo_surface,
            x=0.3,
            y=0.5,
            centered=True
        )

        self.title = TextBox(
            "Wiggle",
            font_path=styles.FONT,
            font_size=styles.FONT_LOGO,
            color=styles.COLOR_HIGHLIGHT,
            x=0.65,
            y=0.44,
            centered=True,
            outline_color=styles.COLOR_TITLE,
            outline_width=8
        )

        self.subtitle = TextBox(
            "FrameStudio",
            font_path=styles.FONT,
            font_size=styles.FONT_SUB_TITLE,
            color=styles.COLOR_TITLE,
            x=0.65,
            y=0.62,
            centered=True
        )

        self.copyright = TextBox(
            "© 2026 Wiedisoft — Non-commercial license",
            font_path=styles.FONT,
            font_size=styles.FONT_SMALL,
            color=styles.COLOR_TITLE,
            x=0.89,
            y=0.98,
        )

    def render(self):
        surf = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA)
        self.logo.draw(surf)
        self.title.draw(surf)
        self.subtitle.draw(surf)
        self.copyright.draw(surf)
        return surf

    def show_splash(self):
        self.screen.blit(self.render(), (0, 0))
        pygame.display.flip()
