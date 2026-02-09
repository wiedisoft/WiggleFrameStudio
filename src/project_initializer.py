import logging

from ui.dialog import show_dialog
from ui.splash_screen import SplashScreen
from utils.files import check_frames, delete_files, get_last_frame_number

logger = logging.getLogger(__name__)


class ProjectInitializer:
    def __init__(self, screen):
        self.screen = screen

    def initialize(self):
        self._show_splash()

        if self._frames_exist():
            self._handle_existing_frames()

        return self._determine_start_frame()

    def _show_splash(self):
        splash = SplashScreen(self.screen)
        splash.show_splash()

    def _frames_exist(self):
        return check_frames() > 0

    def _handle_existing_frames(self):
        user_choice = show_dialog(self.screen, "dialogs.frames_exists")

        match user_choice:
            case "no":
                logger.info("User chose to start a new movie; deleting existing frames")
                delete_files()
            case "yes":
                logger.info("User chose to resume last movie; keeping existing frames")
            case _:
                logger.warning(f"Unexpected dialog result: {user_choice}")

    def _determine_start_frame(self):
        return get_last_frame_number()
