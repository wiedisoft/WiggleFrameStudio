import pygame

import resources.styles as styles
from ui.components.ui_component import UIComponent


class TextBox(UIComponent):
    def __init__(
        self,
        text,
        font_path=None,
        font_size=None,
        color=(255, 255, 255),
        x=0,
        y=0,
        visible=True,
        outline_color=None,
        outline_width=0,
        padding=0,
        centered=True,
    ):
        super().__init__(x=x, y=y, visible=visible, centered=centered)

        self.text = text
        self.font = None
        self.font_path = font_path
        self.font_size = font_size
        self.color = color
        self.outline_color = outline_color
        self.outline_width = outline_width
        self.padding = padding

        self.rendered = None
        self.width = 0
        self.height = 0

    def _ensure_font(self, surface):
        if self.font is not None:
            return

        screen_h = surface.get_height()
        px = int(screen_h * (self.font_size / 100.0))

        self.font = pygame.font.Font(self.font_path, px)

    def update_surface(self):
        normal_font = self.font
        fa_font = pygame.font.Font(styles.ICONS, normal_font.get_height())

        glyphs = []
        total_width = 0
        max_height = 0

        for char in self.text:
            if "\uf000" <= char <= "\uf8ff":
                glyph = fa_font.render(char, True, self.color)
            else:
                glyph = normal_font.render(char, True, self.color)

            glyphs.append((char, glyph))
            total_width += glyph.get_width()
            max_height = max(max_height, glyph.get_height())

        pad = self.outline_width * 2 + self.padding * 2
        surf = pygame.Surface((total_width + pad, max_height + pad), pygame.SRCALPHA)

        cx = pad // 2
        cy = pad // 2

        if self.outline_color and self.outline_width > 0:
            for dx in range(-self.outline_width, self.outline_width + 1):
                for dy in range(-self.outline_width, self.outline_width + 1):
                    if dx * dx + dy * dy <= self.outline_width * self.outline_width:
                        ox = cx + dx
                        oy = cy + dy
                        x = ox

                        for char, _ in glyphs:
                            if "\uf000" <= char <= "\uf8ff":
                                outline_glyph = fa_font.render(char, True,
                                                               self.outline_color)
                            else:
                                outline_glyph = normal_font.render(char, True,
                                                                   self.outline_color)

                            surf.blit(outline_glyph, (x, oy))
                            x += outline_glyph.get_width()

        x = cx
        for char, glyph in glyphs:
            surf.blit(glyph, (x, cy))
            x += glyph.get_width()

        self.rendered = surf
        self.width, self.height = surf.get_size()

    def set_text(self, new_text):
        self.text = new_text
        self.rendered = None

    def draw(self, surface):
        if not self.visible:
            return

        self._ensure_font(surface)
        if self.rendered is None:
            self.update_surface()

        screen_w = surface.get_width()
        screen_h = surface.get_height()
        x, y = self.get_draw_position(screen_w, screen_h)
        surface.blit(self.rendered, (x, y))
