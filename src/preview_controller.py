import resources.core as core
from utils.files import count_frames


class PreviewController:
    def __init__(self, gui, movie_info):
        self.gui = gui
        self.movie_info = movie_info

    def toggle_preview(self):
        self.gui.capture_mode = not self.gui.capture_mode

        frames = count_frames()

        if not self.gui.capture_mode:
            self.gui.movie_information.set_text(
                core.translate.t(
                    "main_ui.movie_preview",
                    current=1,
                    total=frames
                )
            )
            self.gui.frame_player_view.reset()
        else:
            self.movie_info.update()
