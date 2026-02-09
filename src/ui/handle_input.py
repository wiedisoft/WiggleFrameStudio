import time

import pygame

from utils.gpio_manager import GPIOManager
from utils.logger import setup_logger

logger = setup_logger(__name__)


class InputHandler:
    def __init__(
        self,
        on_take_photo,
        on_delete_last_frame,
        on_preview,
        on_delete_project,
        on_export,
        on_quit
    ):
        self.on_take_photo = on_take_photo
        self.on_delete_last_frame = on_delete_last_frame
        self.on_preview = on_preview
        self.on_delete_project = on_delete_project
        self.on_export = on_export
        self.on_quit = on_quit
        self.last_gpio_time = {}
        self.gpio_debounce_ms = 1000

        self.gpio = GPIOManager(
            on_take_photo=on_take_photo,
            on_delete_last_frame=on_delete_last_frame,
            on_preview=on_preview,
            on_delete_project=on_delete_project,
            on_export=on_export,
        )

        self.keymap = {
            pygame.K_SPACE: self.on_take_photo,
            pygame.K_BACKSPACE: self.on_delete_last_frame,
            pygame.K_LALT: self.on_preview,
            pygame.K_DELETE: self.on_delete_project,
            pygame.K_RETURN: self.on_export,
            pygame.K_ESCAPE: self.on_quit,
        }

    def handle_event(self, event):
        if event.type == pygame.QUIT:
            self.on_quit()
            return

        if event.type == pygame.KEYDOWN:
            action = self.keymap.get(event.key)
            if action:
                action()
            return

        if event.type == pygame.USEREVENT and getattr(event, "action", None) == "gpio":
            pin = event.pin
            now = time.time() * 1000

            last = self.last_gpio_time.get(pin, 0)
            if now - last < self.gpio_debounce_ms:
                return

            self.last_gpio_time[pin] = now

            callback = self.gpio.get_action(pin)
            if callback:
                callback()
