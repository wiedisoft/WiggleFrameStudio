import logging
import threading

import pygame

import media.movie as movie

logger = logging.getLogger(__name__)


class ExportController:
    RESET_DELAY = 5000

    def __init__(self, gui):
        self.gui = gui
        self.thread = None
        self.reset_at = None

    def start_export(self):
        if self.thread is not None:
            logger.warning("Export already running")
            return

        self.gui.show_progressbar = True

        self.thread = threading.Thread(
            target=movie.export_movie,
            args=(self.gui,),
            daemon=True
        )
        self.thread.start()

    def update(self):
        if self.thread is not None and not self.thread.is_alive():
            self.reset_at = pygame.time.get_ticks() + self.RESET_DELAY
            self.thread = None

        if self.reset_at is not None and pygame.time.get_ticks() >= self.reset_at:
            self._reset_ui()

    def _reset_ui(self):
        self.gui.show_progressbar = False
        self.gui.set_export_progress(None)
        self.gui.set_status_text("")
        self.reset_at = None
