import resources.core as core
from media.movie import get_movie_length
from utils.files import count_frames


class MovieInfoController:
    def __init__(self, gui, camera):
        self.gui = gui
        self.camera = camera

    def update(self):
        frames = count_frames()
        self.camera.frame_number = frames
        self.gui.movie_information.set_text(
            core.translate.t(
                "main_ui.movie_information",
                count=frames,
                length=get_movie_length(frames)
            )
        )
