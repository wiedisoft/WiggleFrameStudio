import pygame

import resources.styles as styles
from export_controller import ExportController
from media.camera import Camera
from movie_info_controller import MovieInfoController
from preview_controller import PreviewController
from project_controller import ProjectController
from project_initializer import ProjectInitializer
from ui.handle_input import InputHandler
from ui.main_ui import MainGUI
from utils.files import delete_last_frame
from utils.logger import setup_logger

logger = setup_logger(__name__)


class MainApp:
    def __init__(self):
        logger.info("Starting WiggleFrameStudio")

        pygame.display.set_caption("WiggleFrameStudio")
        pygame.display.set_icon(pygame.image.load("assets/icon.png"))
        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        self.screen.fill(styles.BACKGROUND_COLOR)

        start_frame = ProjectInitializer(self.screen).initialize()
        self.gui = MainGUI(self.screen)
        self.exporter = ExportController(self.gui)
        self.camera = Camera(start_frame)
        self.movie_info = MovieInfoController(self.gui, self.camera)
        self.camera.set_movie_info(self.movie_info)
        self.project_controller = ProjectController(self.gui, self.movie_info,
                                                    on_quit=self.quit,
                                                    on_delete=self.movie_info.update())
        self.preview_controller = PreviewController(self.gui, self.movie_info)
        self.input_handler = InputHandler(
            on_take_photo=self.camera.capture_photo,
            on_delete_last_frame=self.delete_last_frame,
            on_preview=self.preview_controller.toggle_preview,
            on_delete_project=self.project_controller.delete_project,
            on_export=self.save_movie, on_quit=self.quit)
        self.running = True

    def delete_last_frame(self):
        if delete_last_frame():
            self.movie_info.update()

    def save_movie(self):
        self.exporter.start_export()

    def run(self):
        logger.info("Running")
        while self.running:
            if not self.gui.show_progressbar:
                for event in pygame.event.get():
                    self.input_handler.handle_event(event)
            frame = self.camera.get_frame()
            self.gui.display_frame(frame)
            self.exporter.update()
        self.quit()

    def quit(self):
        if self.camera is not None:
            self.camera.stop()
        self.running = False
        pygame.quit()
        exit()
