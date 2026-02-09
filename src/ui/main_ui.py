from queue import Queue

import pygame

import resources.core as core
import resources.styles as styles
from media.movie import get_movie_length
from ui.components.frame_player_view import FramePlayerView
from ui.components.frame_view import FrameView
from ui.components.progress_bar import ProgressBar
from ui.components.text_box import TextBox
from utils.files import count_frames


class MainGUI:
    def __init__(self, screen):
        self.gui_updates = Queue()
        self.frame = None
        self.screen = screen
        self.export_progress = None
        self.clock = pygame.time.Clock()
        self.show_progressbar = False

        self.capture_mode = True
        self.frame_view = FrameView(x=0.5, y=0.5, centered=True)

        frames = count_frames()
        self.movie_information = TextBox(
            core.translate.t("main_ui.movie_information", count=frames,
                             length=get_movie_length(frames)),
            font_path=styles.FONT,
            font_size=styles.FONT_SMALL,
            color=styles.COLOR_TITLE,
            x=0.1,
            y=0.105,
            centered=False)

        self.frame_player_view = FramePlayerView(x=0.5, y=0.5, centered=True,
                                                 on_frame_change=self.on_player_frame_change)

        self.title = TextBox(
            "WiggleFrameStudio",
            font_path=styles.FONT,
            font_size=styles.FONT_REGULAR,
            color=styles.COLOR_HIGHLIGHT,
            x=0.75,
            y=0.06,
            outline_color=styles.COLOR_TITLE,
            outline_width=8,
            centered=True)

        self.progress_bar = ProgressBar(
            width=0.4,
            height=0.04,
            x=0.5,
            y=0.9,
            fill_color=styles.COLOR_HIGHLIGHT,
            bg_color=styles.BACKGROUND_COLOR,
            border_width=8,
            centered=True
        )

        self.status_text = TextBox(
            "status",
            font_path=styles.FONT,
            font_size=styles.FONT_SMALL,
            color=styles.COLOR_TITLE,
            x=0.5,
            y=0.9,
            centered=True
        )

    def on_player_frame_change(self, index, total):
        self.movie_information.set_text(
            core.translate.t("main_ui.movie_preview", current=index, total=total))

    def display_frame(self, frame, fps=30):
        self.frame = frame
        self.screen.fill(styles.BACKGROUND_COLOR)

        if self.capture_mode:
            self.frame_view.set_frame(frame)
            self.frame_view.draw(self.screen)
        else:
            self.frame_player_view.draw(self.screen)

        self.movie_information.draw(self.screen)
        self.title.draw(self.screen)

        if self.show_progressbar:
            self.progress_bar.draw(self.screen)
            self.status_text.draw(self.screen)

        while not self.gui_updates.empty():
            key, value = self.gui_updates.get()
            if key == "status":
                self.status_text.set_text(value)

        pygame.display.flip()
        self.tick(fps)

    def tick(self, fps=30):
        self.clock.tick(fps)

    def set_status_text(self, text):
        self.gui_updates.put(("status", text))

    def set_export_progress(self, value):
        self.progress_bar.set_progress(value)
